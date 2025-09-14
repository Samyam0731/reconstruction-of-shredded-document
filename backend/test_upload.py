# test_upload.py
import requests

url = "http://127.0.0.1:8000/upload"
files = {"files": open("test.png", "rb")}  # replace with your actual file
resp = requests.post(url, files=files)

print(resp.status_code)
print(resp.json())
