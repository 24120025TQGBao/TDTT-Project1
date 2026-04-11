import requests
import os
import json

BASE_URL = "http://127.0.0.1:8000"
PREDICT_URL = f"{BASE_URL}/predict"

TEST_FILES = [
	"testing_files/handwriting.webp",
	"testing_files/quotes1.jpg",
	"testing_files/2Bnot2B.jpeg",
]


def print_section(title):
	print("\n" + "=" * 60)
	print(title)
	print("=" * 60)


def print_response(response):
	print("Status code:", response.status_code)
	try:
		data = response.json()
		print("Response JSON:")
		print(json.dumps(data, indent=4, ensure_ascii=False))
	except Exception:
		print("Response text:", response.text)


def get_content_type(file_path):
	ext = os.path.splitext(file_path)[1].lower()

	if ext == ".jpg" or ext == ".jpeg":
		return "image/jpeg"
	elif ext == ".png":
		return "image/png"
	elif ext == ".webp":
		return "image/webp"
	elif ext == ".pdf":
		return "application/pdf"

	return "application/octet-stream"


def test_root():
	print_section("TEST GET /")
	try:
		response = requests.get(f"{BASE_URL}/", timeout=30)
		print_response(response)
	except requests.RequestException as e:
		print("Request error:", e)


def test_health():
	print_section("TEST GET /health")
	try:
		response = requests.get(f"{BASE_URL}/health", timeout=30)
		print_response(response)
	except requests.RequestException as e:
		print("Request error:", e)


def test_predict_with_valid_file(file_path):
	print_section(f"TEST POST /predict với file hợp lệ: {file_path}")

	if not os.path.exists(file_path):
		print("File không tồn tại:", file_path)
		return

	content_type = get_content_type(file_path)

	try:
		with open(file_path, "rb") as f:
			files = {
				"file": (os.path.basename(file_path), f, content_type)
			}
			response = requests.post(PREDICT_URL, files=files, timeout=300)

		print_response(response)

	except requests.RequestException as e:
		print("Request error:", e)


def test_predict_with_text_file():
	print_section("TEST POST /predict với file .txt không hợp lệ")

	temp_file = "testing_files/test.txt"

	try:
		with open(temp_file, "w", encoding="utf-8") as f:
			f.write("Đây không phải là ảnh hoặc PDF.")

		with open(temp_file, "rb") as f:
			files = {
				"file": ("test.txt", f, "text/plain")
			}
			response = requests.post(PREDICT_URL, files=files, timeout=30)

		print_response(response)

	except requests.RequestException as e:
		print("Request error:", e)

	finally:
		if os.path.exists(temp_file):
			os.remove(temp_file)


def test_predict_without_file():
	print_section("TEST POST /predict không gửi file")

	try:
		response = requests.post(PREDICT_URL, timeout=30)
		print_response(response)
	except requests.RequestException as e:
		print("Request error:", e)


def test_predict_with_empty_file():
	print_section("TEST POST /predict với file rỗng")

	temp_file = "testing_files/empty.png"

	try:
		with open(temp_file, "wb") as f:
			pass

		with open(temp_file, "rb") as f:
			files = {
				"file": ("empty.png", f, "image/png")
			}
			response = requests.post(PREDICT_URL, files=files, timeout=30)

		print_response(response)

	except requests.RequestException as e:
		print("Request error:", e)

	finally:
		#if os.path.exists(temp_file):
			#os.remove(temp_file)


def test_predict_with_fake_image():
	print_section("TEST POST /predict với file giả ảnh")

	temp_file = "testing_files/fake.jpg"

	try:
		with open(temp_file, "w", encoding="utf-8") as f:
			f.write("Đây là file text nhưng giả đuôi jpg.")

		with open(temp_file, "rb") as f:
			files = {
				"file": ("fake.jpg", f, "image/jpeg")
			}
			response = requests.post(PREDICT_URL, files=files, timeout=30)

		print_response(response)

	except requests.RequestException as e:
		print("Request error:", e)

	finally:
		if os.path.exists(temp_file):
			os.remove(temp_file)


def main():
	test_root()
	test_health()

	for file_path in TEST_FILES:
		test_predict_with_valid_file(file_path)

	test_predict_with_text_file()
	test_predict_without_file()
	test_predict_with_empty_file()
	test_predict_with_fake_image()


if __name__ == "__main__":
	main()