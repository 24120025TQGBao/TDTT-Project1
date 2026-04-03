from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

app = FastAPI(
	title="LFM2.5 Text Generation API",
	description="FastAPI dùng mô hình LiquidAI/LFM2.5-350M để sinh văn bản",
	version="1.0.0"
)

MODEL_ID = "LiquidAI/LFM2.5-350M"

# Load model 1 lần khi khởi động server
try:
	model = AutoModelForCausalLM.from_pretrained(
		MODEL_ID,
		device_map="auto",
		torch_dtype=torch.bfloat16,
	)
	tokenizer = AutoTokenizer.from_pretrained(MODEL_ID)
except Exception as e:
	model = None
	tokenizer = None
	model_error = str(e)
else:
	model_error = None


class GenerateRequest(BaseModel):
	prompt: str = Field(..., min_length=1, max_length=2000)
	max_new_tokens: int = Field(default=128, ge=1, le=512)
	temperature: float = Field(default=0.7, ge=0.0, le=2.0)
	top_k: int = Field(default=50, ge=1, le=100)
	repetition_penalty: float = Field(default=1.05, ge=0.5, le=2.0)


@app.get("/")
def root():
	return {
		"message": "Welcome to LFM2.5 Text Generation API",
		"model": MODEL_ID,
		"task": "text-generation"
	}


@app.get("/health")
def health():
	if model is None or tokenizer is None:
		return {
			"status": "error",
			"model_loaded": False,
			"detail": model_error
		}
	return {
		"status": "ok",
		"model_loaded": True,
		"model": MODEL_ID
	}


@app.post("/generate")
def generate_text(data: GenerateRequest):
	if model is None or tokenizer is None:
		raise HTTPException(
			status_code=500,
			detail=f"Model not loaded: {model_error}"
		)

	try:
		inputs = tokenizer.apply_chat_template(
			[{"role": "user", "content": data.prompt}],
			add_generation_prompt=True,
			tokenize=True,
			return_tensors="pt",
			return_dict=True
		)

		inputs = {k: v.to(model.device) for k, v in inputs.items()}

		with torch.no_grad():
			output = model.generate(
				**inputs,
				do_sample=True,
				temperature=data.temperature,
				top_k=data.top_k,
				repetition_penalty=data.repetition_penalty,
				max_new_tokens=data.max_new_tokens
			)

		input_length = inputs["input_ids"].shape[1]
		generated_ids = output[0][input_length:]
		generated_text = tokenizer.decode(
			generated_ids,
			skip_special_tokens=True
		)

		return {
			"model": MODEL_ID,
			"prompt": data.prompt,
			"generated_text": generated_text.strip(),
			"parameters": {
				"max_new_tokens": data.max_new_tokens,
				"temperature": data.temperature,
				"top_k": data.top_k,
				"repetition_penalty": data.repetition_penalty
			}
		}

	except Exception as e:
		raise HTTPException(status_code=500, detail=str(e))