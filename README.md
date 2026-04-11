# LightOn OCR API

## Thông tin sinh viên

* Họ tên: Thiều Quới Gia Bảo
* MSSV: 24120025
* Môn học: Tư Duy Tính Toán
* Mã lớp: 24CTT5
* Khoa: Công Nghệ Thông Tin
* Trường: Trường Đại học Khoa học tự nhiên, Đại học Quốc gia Thành phố Hồ Chí Minh

---

## Mô hình sử dụng

* **Tên mô hình**: lightonai/LightOnOCR-2-1B
* **Link Hugging Face**: [https://huggingface.co/lightonai/LightOnOCR-2-1B](https://huggingface.co/lightonai/LightOnOCR-2-1B)

LightOnOCR-2 là mô hình **vision-language (VLM)** với khoảng **1B tham số**, thực hiện OCR theo hướng **end-to-end**, không cần pipeline nhiều bước.

---
### Điểm nổi bật
- ⚡ **Tốc độ cao**:
  - Nhanh hơn 3.3× so với Chandra OCR  
  - 1.7× so với OlmOCR  
  - 5× so với dots.ocr  
  - 2× so với PaddleOCR-VL-0.9B  
  - 1.73× so với DeepSeekOCR  

- 💸 **Hiệu quả chi phí**:
  - Xử lý ~5.71 trang/giây trên 1 GPU H100  
  - Tương đương ~493,000 trang/ngày  
  - Chi phí < $0.01 / 1,000 trang  

- 🧠 **End-to-End**:
  - Mô hình fully differentiable  
  - Không cần pipeline OCR bên ngoài  

- 🧾 **Đa dạng dữ liệu**:
  - Xử lý tốt bảng, hóa đơn, biểu mẫu  
  - Hỗ trợ layout nhiều cột  
  - Nhận diện công thức toán học  

Nhờ các đặc điểm trên, mô hình phù hợp cho các bài toán như:
- trích xuất văn bản từ tài liệu số hóa  
- xử lý hóa đơn, biểu mẫu  
- đọc tài liệu học thuật hoặc PDF phức tạp  

---

## Mô tả hệ thống

Hệ thống xây dựng một **Web API bằng FastAPI** để thực hiện OCR từ:

* ảnh (JPG, PNG, WEBP, …)
* file PDF

Người dùng gửi file → API xử lý → trả về text dưới dạng JSON.

---


## Ví dụ kết quả OCR

![2Bnot2B](testing_files/2Bnot2B.jpeg)

>ocr_text: "To be or not
>to be,
>that is the
>question."
>— WILLIAM SHAKESPEARE

---

![handwriting](testing_files/handwriting.webp)

>ocr_text: "Today is Thursday, October 30th — But it definitely feels like a Friday. I’m already considering making a second cup of coffee — and I haven’t even finished my first. Do I have a problem?

>Sometimes I’ll flip through older notes I’ve taken and my handwriting is unrecognizable. Perhaps it depends on the type of pen I use. I’ve tried writing in all caps but it looks so FORCED AND UNNATURAL.

>Often times, I’ll just take notes on my laptop, but I still seem to gravitate toward pen and paper. Any advice on what to I’m prove? I already feel stressed out looking back at what I’ve just written — it looks like 3 different people wrote this!!"



---

## Kiến trúc hệ thống

```mermaid
graph TD
	A["Client (Python / Browser)"]
	B["FastAPI Server (localhost:8000)"]
	C["LightOnOCR Model"]

	A -->|HTTP Request| B
	B --> C
	C --> B
	B -->|JSON Response| A
```

---

## Cài đặt

### 1. Tạo môi trường ảo

```bash
python -m venv .venv
source .venv/bin/activate
```

### 2. Cài đặt thư viện

```bash
pip install -r requirements.txt
```

---

## Chạy chương trình

```bash
uvicorn app:app --host 0.0.0.0 --port 8000 --reload
```

Server chạy tại:

```
http://localhost:8000
```

---

## API Endpoints

### 1. GET `/`

Kiểm tra API

**Response**

```json
{
  "message": "Welcome to LightOn OCR API",
  "model": "lightonai/LightOnOCR-2-1B",
  "task": "ocr"
}
```

---

### 2. GET `/health`

Kiểm tra trạng thái model

```json
{
  "status": "ok",
  "model_loaded": true,
  "model": "lightonai/LightOnOCR-2-1B"
}
```

---

### 3. POST `/predict`

Thực hiện OCR

* Method: `POST`
* Content-Type: `multipart/form-data`
* Body:

  * `file`: ảnh hoặc PDF

---

## Ví dụ sử dụng

### Python

```python
import requests

url = "http://localhost:8000/predict"

with open("image.jpg", "rb") as f:
	files = {
		"file": ("image.jpg", f, "image/jpeg")
	}
	response = requests.post(url, files=files)

print(response.json())
```

---

## Response

### 1. Ảnh

```json
{
  "filename": "quotes1.jpg",
  "content_type": "image/jpeg",
  "ocr_text": "To be or not to be..."
}
```

---

### 2. PDF

```json
{
  "filename": "document.pdf",
  "content_type": "application/pdf",
  "pages": 3,
  "ocr_text": "Nội dung OCR..."
}
```

---

## Các trường hợp lỗi

### 1. File không hợp lệ

```json
{
  "detail": "File must be an image or PDF"
}
```

**Status:** 400

---

### 2. Không gửi file

```json
{
  "detail": [
    {
      "loc": ["body", "file"],
      "msg": "Field required"
    }
  ]
}
```

**Status:** 422

---

### 3. File rỗng

```json
{
  "detail": "OCR inference error: ..."
}
```

**Status:** 500

---

### 4. File giả ảnh (fake image)

```json
{
  "detail": "OCR inference error: cannot identify image file ..."
}
```

**Status:** 500

---

### 5. PDF lỗi / không đọc được

```json
{
  "detail": "OCR inference error: ..."
}
```

**Status:** 500

---

### 6. Model chưa load

```json
{
  "detail": "Model is not loaded"
}
```

**Status:** 500

---

## Kiểm thử API

Sử dụng file:

```
api_test.py
```

Chạy:

```bash
python api_test.py
```

Script sẽ kiểm tra:

* GET `/`
* GET `/health`
* OCR ảnh hợp lệ
* OCR PDF
* file `.txt`
* file rỗng
* file giả ảnh
* request thiếu file

---

## Dữ liệu kiểm thử

* `handwriting.webp`
* `quotes1.jpg`
* `2Bnot2B.jpeg`
* `document.pdf`

---

## Video Demo

[![Watch Demo](https://img.youtube.com/vi/qUly5DwMK50/0.jpg)](https://youtu.be/qUly5DwMK50)

---

## Ghi chú

* API chạy local, không cần deploy cloud
* Hỗ trợ cả ảnh và PDF
* Model tối ưu cho:

  * tài liệu in
  * PDF học thuật
* Hạn chế:

  * chữ viết tay không ổn định
  * một số ngôn ngữ ngoài Latin có thể kém chính xác 
