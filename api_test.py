import requests
import os

BASE_URL = "https://wxipy-14-169-13-143.run.pinggy-free.link"
PREDICT_URL = f"{BASE_URL}/predict"

TEST_FILES = [
	"handwriting.webp",
	"quotes1.jpg",
	"2Bnot2B.jpeg",
	"document.pdf"
]


def print_section(title):
	print("\n" + "=" * 60)
	print(title)
	print("=" * 60)


def test_root():
	print_section("TEST GET /")
	try:
		response = requests.get(f"{BASE_URL}/", timeout=30)
		print("Status code:", response.status_code)
		try:
			print("Response JSON:", response.json())
		except:
			print("Response text:", response.text)
	except requests.RequestException as e:
		print("Request error:", e)


def test_health():
	print_section("TEST GET /health")
	try:
		response = requests.get(f"{BASE_URL}/health", timeout=30)
		print("Status code:", response.status_code)
		try:
			print("Response JSON:", response.json())
		except:
			print("Response text:", response.text)
	except requests.RequestException as e:
		print("Request error:", e)


def test_predict_with_image(file_path):
	print_section(f"TEST POST /predict với file: {file_path}")

	if not os.path.exists(file_path):
		print("File không tồn tại:", file_path)
		return

	content_type = "image/png"
	ext = os.path.splitext(file_path)[1].lower()

	if ext == ".jpg" or ext == ".jpeg":
		content_type = "image/jpeg"
	elif ext == ".png":
		content_type = "image/png"
	elif ext == ".webp":
		content_type = "image/webp"
	elif ext == ".pdf":
		content_type = "application/pdf"

	try:
		with open(file_path, "rb") as f:
			files = {
				"file": (os.path.basename(file_path), f, content_type)
			}

			response = requests.post(PREDICT_URL, files=files, timeout=300)

		print("Status code:", response.status_code)

		try:
			data = response.json()
			print("Response JSON:")
			for key, value in data.items():
				print(f"{key}: {value}")
		except:
			print("Response text:", response.text)

	except requests.RequestException as e:
		print("Request error:", e)


def test_predict_with_invalid_file():
	print_section("TEST POST /predict với file không hợp lệ")

	temp_file = "test.txt"

	try:
		with open(temp_file, "w", encoding="utf-8") as f:
			f.write("Đây không phải là file ảnh.")

		with open(temp_file, "rb") as f:
			files = {
				"file": ("test.txt", f, "text/plain")
			}

			response = requests.post(PREDICT_URL, files=files, timeout=30)

		print("Status code:", response.status_code)

		try:
			print("Response JSON:", response.json())
		except:
			print("Response text:", response.text)

	except requests.RequestException as e:
		print("Request error:", e)

	finally:
		if os.path.exists(temp_file):
			os.remove(temp_file)


def main():
	test_root()
	test_health()

	for file_path in TEST_FILES:
		test_predict_with_image(file_path)

	test_predict_with_invalid_file()


if __name__ == "__main__":
	main()