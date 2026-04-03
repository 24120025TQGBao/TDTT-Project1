Dưới đây là bản `README.md` hoàn chỉnh, đúng format yêu cầu bài và đủ nội dung để nộp:

---

# LFM2.5 Text Generation API

## Thông tin sinh viên

* Họ tên: Thiều Quới Gia Bảo
* MSSV: 24120025
* Môn: Tư duy tính toán

---

## Mô hình sử dụng

* Model: LiquidAI/LFM2.5-350M
* Link: [https://huggingface.co/LiquidAI/LFM2.5-350M](https://huggingface.co/LiquidAI/LFM2.5-350M)

---

## Mô tả hệ thống

Hệ thống xây dựng một Web API bằng FastAPI để sinh văn bản từ prompt do người dùng cung cấp. API sử dụng mô hình LFM2.5-350M từ nền tảng Hugging Face để thực hiện sinh văn bản theo ngữ cảnh.

Hệ thống hỗ trợ:

* Sinh văn bản từ câu hỏi hoặc yêu cầu bất kỳ
* Tùy chỉnh tham số sinh (temperature, top_k, max tokens,…)
* Trả kết quả dưới dạng JSON

---

## Cài đặt thư viện

```bash
pip install -r requirements.txt
```

---

## Hướng dẫn chạy chương trình

### Bước 1: Kích hoạt môi trường ảo

```bash
source .venv/bin/activate
```

### Bước 2: Chạy FastAPI server

```bash
python -m uvicorn app:app --reload
```

### Bước 3: Truy cập API

* Swagger UI: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
* Trang chính: [http://127.0.0.1:8000/](http://127.0.0.1:8000/)
* Health check: [http://127.0.0.1:8000/health](http://127.0.0.1:8000/health)

---

## Hướng dẫn gọi API và ví dụ request/response

### Endpoint chính

```
POST /generate
```

### Ví dụ request

```json
{
	"prompt": "What is C. elegans?",
	"max_new_tokens": 100,
	"temperature": 0.3,
	"top_k": 50,
	"repetition_penalty": 1.05
}
```

### Ví dụ Python (requests)

```python
import requests

url = "http://127.0.0.1:8000/generate"

data = {
	"prompt": "Describe Computational Thinking Course for undergraduate level.",
	"max_new_tokens": 100,
	"temperature": 0.5,
	"top_k": 50,
	"repetition_penalty": 1.05
}

response = requests.post(url, json=data)
print(response.json())
```

### Ví dụ response

```json
{
    "model": "LiquidAI/LFM2.5-350M",
    "prompt": "Describe Computational Thinking Course for undergraduate level.",
    "generated_text": "A **Computational Thinking Course** for undergraduate students is designed to equip learners with essential skills and strategies for analyzing problems, solving them, and applying mathematical reasoning in real-world contexts. It combines theoretical foundations with practical exercises, fostering both analytical thinking and creativity. Here's a structured overview of such a course:\n\n---\n\n### **Course Objectives**\n1. **Develop problem-solving skills** through hands-on practice with diverse scenarios.\n2. **Understand computational concepts** (e.g., algorithms,",
    "parameters": {
        "max_new_tokens": 100,
        "temperature": 0.3,
        "top_k": 50,
        "repetition_penalty": 1.05
    }
}
```

---

## Các endpoint khác

### GET /

Trả về thông tin giới thiệu hệ thống

### GET /health

Kiểm tra trạng thái hoạt động của hệ thống

---

## Cấu trúc project

```
.
├── app.py
├── test_api.py
├── requirements.txt
├── README.md
└── notebook.ipynb (nếu có)
```

---

## File kiểm thử API

File `test_api.py` dùng để gửi request thử nghiệm tới API bằng thư viện `requests`.

---

## Xử lý lỗi

API có xử lý các trường hợp:

* Thiếu dữ liệu đầu vào (`prompt` rỗng)
* Tham số không hợp lệ
* Lỗi khi load model
* Lỗi trong quá trình sinh văn bản

---

## Liên kết video demo

* Link video: *(thêm link YouTube / Google Drive tại đây)*

Video demo bao gồm:

* Giới thiệu mô hình
* Cấu trúc source code
* Chạy chương trình
* Test API với ít nhất 2 input
* Giải thích kết quả

---

## Ghi chú

* Mô hình chạy tốt nhất trên GPU, nhưng vẫn có thể chạy trên CPU (chậm hơn)
* Nếu gặp lỗi với transformers, có thể cần dùng bản mới nhất từ GitHub

```bash
pip install git+https://github.com/huggingface/transformers.git
```

---