# LightOn OCR API

## Thông tin sinh viên
- Họ tên: Thiều Quới Gia Bảo  
- MSSV: 24120025  
- Môn học: Tư Duy Tính Toán
- Mã lớp: 24CTT5
- Khoa: Công Nghệ Thông Tin
- Trường: Trường Đại học Khoa học tự nhiên, Đại học Quốc gia Thành phố Hồ Chí Minh 

---

## Mô hình sử dụng
- **Tên mô hình**: lightonai/LightOnOCR-2-1B  
- **Link Hugging Face**: https://huggingface.co/lightonai/LightOnOCR-2-1B  

**LightOnOCR-2** là một mô hình **vision-language** với khoảng **1 tỷ tham số (1B parameters)**, được thiết kế để chuyển đổi tài liệu (PDF, scan, hình ảnh) thành văn bản sạch, có thứ tự tự nhiên mà không cần pipeline OCR nhiều bước phức tạp.

Phiên bản thứ hai này được huấn luyện trên tập dữ liệu lớn hơn và chất lượng cao hơn, cải thiện khả năng xử lý:
- tiếng Pháp,
- tài liệu arXiv,
- tài liệu scan,
- định dạng LaTeX,
- và chuẩn hóa văn bản tốt hơn.

LightOnOCR-2 đạt hiệu năng **state-of-the-art trên OlmOCR-Bench**, trong khi nhỏ hơn khoảng **9 lần** và nhanh hơn đáng kể so với các phương pháp OCR khác.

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
Hệ thống xây dựng một Web API bằng **FastAPI** để thực hiện nhận dạng ký tự quang học (OCR) từ hình ảnh, sử dụng mô hình **LightOnOCR-2-1B**.

API được triển khai trên máy local và được **expose ra internet thông qua SSH Reverse Tunnel (Pinggy)**, cho phép người dùng bên ngoài có thể truy cập và sử dụng mà không cần deploy lên server cloud.

Người dùng gửi file ảnh (PNG, JPG, JPEG, WEBP, ...) đến API thông qua URL public của Pinggy.  
Hệ thống sẽ xử lý ảnh đầu vào, đưa qua mô hình OCR và trả về nội dung văn bản được nhận dạng dưới dạng JSON.

Kết quả trả về bao gồm:
- tên file,
- loại file,
- nội dung văn bản trích xuất từ ảnh.

Ngoài ra, hệ thống còn cung cấp các endpoint kiểm tra trạng thái hoạt động (`/`, `/health`) nhằm hỗ trợ kiểm thử và giám sát.

---
![2Bnot2B](2Bnot2B.jpeg)

>ocr_text: "To be or not  
>to be,  
>that is the  
>question."  
>— WILLIAM SHAKESPEARE
---

---
![handwriting](handwriting.webp)

>ocr_text: "Today is Thursday, October 30th — But it definitely feels like a Friday. I’m already considering making a second cup of coffee — and I haven’t even finished my first. Do I have a problem?

>Sometimes I’ll flip through older notes I’ve taken and my handwriting is unrecognizable. Perhaps it depends on the type of pen I use. I’ve tried writing in all caps but it looks so FORCED AND UNNATURAL.

>Often times, I’ll just take notes on my laptop, but I still seem to gravitate toward pen and paper. Any advice on what to I’m prove? I already feel stressed out looking back at what I’ve just written — it looks like 3 different people wrote this!!"
## Kiến trúc hệ thống

Hệ thống được triển khai theo mô hình **client–server**. Trong đó, API FastAPI chạy trên máy local và được expose ra internet thông qua **SSH Reverse Tunnel (Pinggy)**.

Về tổng thể, kiến trúc gồm các thành phần chính:
- **Client**: Người dùng hoặc script (Python, browser) gửi request chứa file ảnh  
- **Pinggy**: Cung cấp URL public và chuyển tiếp request về máy local  
- **SSH Tunnel**: Kênh kết nối trung gian giữa internet và server local  
- **FastAPI Server**: Xử lý request và điều phối việc inference  
- **OCR Model (LightOnOCR)**: Thực hiện nhận dạng văn bản từ ảnh  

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
uvicorn app:app --host 0.0.0.0 --port 8000 --reload
````

Server sẽ chạy tại:

```
http://localhost:8000
```

---

### 2. Public API bằng Pinggy

Chạy lệnh:

```bash
ssh -p 443 -R0:localhost:8000 a.pinggy.io
```
> **Lưu ý:** Trong quá trình triển khai, Pinggy được chạy qua cổng `443` để tương thích tốt hơn với mạng hiện tại.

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

  * Ảnh chữ viết tay xấu & khó đọc → OCR đoạn văn chính xác kể cả hoa thường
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
