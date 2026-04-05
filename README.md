# LightOn OCR API

## Thông tin sinh viên
- Họ tên: Thiều Quới Gia Bảo  
- MSSV: 24120025  
- Môn học: Tư Duy Tính Toán  
- Trường: Trường Đại học Khoa Học Tự Nhiên TP.HCM  
- Khoa: Công Nghệ Thông Tin  

---

## Mô hình sử dụng
- **Tên mô hình**: lightonai/LightOnOCR-2-1B  
- **Link Hugging Face**: https://huggingface.co/lightonai/LightOnOCR-2-1B  

---

## Mô tả hệ thống
Hệ thống xây dựng một Web API sử dụng **FastAPI** để thực hiện nhận dạng ký tự quang học (OCR) từ hình ảnh.  

Người dùng gửi một file ảnh (PNG, JPG, WEBP, ...) đến API, hệ thống sẽ:
1. Tiền xử lý ảnh bằng processor của mô hình  
2. Đưa vào mô hình LightOnOCR  
3. Sinh ra văn bản tương ứng với nội dung trong ảnh  

Kết quả trả về dưới dạng JSON gồm:
- tên file  
- loại file  
- nội dung văn bản nhận dạng được  

---
## Kiến trúc hệ thống

Hệ thống được triển khai theo mô hình client–server, trong đó API FastAPI chạy local và được expose ra internet thông qua **SSH Reverse Tunnel (Pinggy)**.

### Luồng hoạt động

1. Client gửi request (ảnh) đến URL public của Pinggy  
2. Pinggy forward request về server local (port 8000)  
3. FastAPI nhận request và xử lý OCR bằng mô hình  
4. Kết quả trả ngược lại qua Pinggy về client  

---

### Sơ đồ hệ thống

```mermaid
graph TD
	A["Client<br/>Browser / Python requests"]
	B["Pinggy Public URL<br/>https://xxxxx.pinggy-free.link"]
	C["SSH Reverse Tunnel"]
	D["FastAPI Server<br/>localhost:8000"]
	E["LightOnOCR Model"]

	A -->|HTTP Request| B
	B -->|Forward| C
	C --> D
	D --> E
	E --> D
	D -->|JSON Response| C
	C --> B
	B --> A
```
---

## Cài đặt thư viện

### 1. Tạo môi trường ảo
```bash
python -m venv .venv
source .venv/bin/activate
````

### 2. Cài đặt thư viện

```bash
pip install -r requirements.txt
```

---

## Hướng dẫn chạy chương trình

### 1. Chạy server FastAPI (local)

```bash
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
````

Server sẽ chạy tại:

```
http://localhost:8000
```

---

### 2. Public API bằng Pinggy

Chạy lệnh:

```bash
ssh -R0:localhost:8000 a.pinggy.io
```

Sau khi chạy, Pinggy sẽ cung cấp một URL dạng:

```
https://xxxxx.pinggy-free.link
```

Ví dụ:

```
https://kfcsl-125-235-239-224.run.pinggy-free.link
```

Đây là URL public để gọi API từ bên ngoài.

---

## Hướng dẫn gọi API

### Base URL

```text
https://kfcsl-125-235-239-224.run.pinggy-free.link
```

---

### 1. Endpoint

#### GET `/`

Kiểm tra API

---

#### GET `/health`

Kiểm tra trạng thái model

---

#### POST `/predict`

Nhận diện văn bản từ ảnh

* Method: POST
* Content-Type: multipart/form-data
* Body:

  * `file`: file ảnh

---

### 2. Ví dụ gọi API bằng Python (Pinggy)

```python
import requests

BASE_URL = "https://kfcsl-125-235-239-224.run.pinggy-free.link"
url = f"{BASE_URL}/predict"

with open("image.jpg", "rb") as f:
	files = {
		"file": ("image.jpg", f, "image/jpeg")
	}
	response = requests.post(url, files=files, timeout=300)

print(response.json())
```

---

### 3. Ví dụ response thành công

```json
{
  "filename": "quotes1.jpg",
  "content_type": "image/jpeg",
  "ocr_text": "To be or not to be..."
}
```

---

### 4. Ví dụ lỗi

```json
{
  "detail": "File must be an image"
}
```

---

## Kiểm thử API (Pinggy)

Đã kiểm thử thành công với các trường hợp:

* `/` → 200 OK
* `/health` → model loaded
* `/predict`:

  * Ảnh handwriting → OCR đoạn văn dài chính xác
  * Ảnh quotes → OCR tiếng Việt tốt
  * Ảnh Shakespeare → OCR đúng format
  * File không hợp lệ → lỗi 400

---

#
---

## Liên kết video demo

(Thêm link video tại đây)

---

```
```
