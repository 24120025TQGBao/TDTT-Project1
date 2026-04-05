from fastapi import FastAPI, HTTPException, UploadFile, File
from transformers import LightOnOcrForConditionalGeneration, LightOnOcrProcessor
from PIL import Image
import torch
import io
import uvicorn

app = FastAPI(
	title="LightOn OCR API",
	description="FastAPI API for OCR using lightonai/LightOnOCR-2-1B",
	version="1.0.0"
)

MODEL_ID = "lightonai/LightOnOCR-2-1B"

model = None
processor = None
device = None
dtype = None


@app.on_event("startup")
def load_model():
	global model, processor, device, dtype

	try:
		if torch.backends.mps.is_available():
			device = "mps"
			dtype = torch.float32
		elif torch.cuda.is_available():
			device = "cuda"
			dtype = torch.bfloat16
		else:
			device = "cpu"
			dtype = torch.float32

		processor = LightOnOcrProcessor.from_pretrained(MODEL_ID)
		model = LightOnOcrForConditionalGeneration.from_pretrained(
			MODEL_ID,
			torch_dtype=dtype
		).to(device)

	except Exception as e:
		print("Model loading error:", e)
		model = None
		processor = None


@app.get("/")
def root():
	return {
		"message": "Welcome to LightOn OCR API",
		"model": MODEL_ID,
		"task": "ocr"
	}


@app.get("/health")
def health():
	return {
		"status": "ok" if model is not None and processor is not None else "error",
		"model_loaded": model is not None and processor is not None,
		"model": MODEL_ID
	}


@app.post("/predict")
async def predict(file: UploadFile = File(...)):
	if model is None or processor is None:
		raise HTTPException(status_code=500, detail="Model is not loaded")

	if not file.content_type or not file.content_type.startswith("image/"):
		raise HTTPException(status_code=400, detail="File must be an image")

	try:
		image_bytes = await file.read()
		image = Image.open(io.BytesIO(image_bytes)).convert("RGB")

		conversation = [
			{
				"role": "user",
				"content": [
					{"type": "image", "image": image}
				]
			}
		]

		inputs = processor.apply_chat_template(
			conversation,
			add_generation_prompt=True,
			tokenize=True,
			return_dict=True,
			return_tensors="pt",
		)

		processed_inputs = {}
		for key, value in inputs.items():
			if hasattr(value, "is_floating_point") and value.is_floating_point():
				processed_inputs[key] = value.to(device=device, dtype=dtype)
			else:
				processed_inputs[key] = value.to(device)

		with torch.no_grad():
			output_ids = model.generate(**processed_inputs, max_new_tokens=1024)

		generated_ids = output_ids[0, processed_inputs["input_ids"].shape[1]:]
		output_text = processor.decode(generated_ids, skip_special_tokens=True)

		return {
			"filename": file.filename,
			"content_type": file.content_type,
			"ocr_text": output_text
		}

	except Exception as e:
		raise HTTPException(status_code=500, detail=f"OCR inference error: {str(e)}")


if __name__ == "__main__":
	uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)