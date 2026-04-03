import requests

url = "http://127.0.0.1:8000/generate"

data_1 = {
	"prompt": "What is C. elegans?",
	"max_new_tokens": 100,
	"temperature": 0.3,
	"top_k": 50,
	"repetition_penalty": 1.05
}

data_2 = {
	"prompt": "Write a short paragraph about artificial intelligence in education.",
	"max_new_tokens": 120,
	"temperature": 0.7,
	"top_k": 50,
	"repetition_penalty": 1.05
}

response_1 = requests.post(url, json=data_1)
print("Test 1")
print(response_1.status_code)
print(response_1.json())
print()

response_2 = requests.post(url, json=data_2)
print("Test 2")
print(response_2.status_code)
print(response_2.json())