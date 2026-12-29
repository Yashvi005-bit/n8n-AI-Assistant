import requests


user_message = "Can you tell me about n8n in 3-4 lines?"

request_message = {"message": user_message}
url = "http://localhost:5678/webhook/709fa388-1767-4327-8e34-5a0abc0cd274"

response = requests.post(url,json=request_message)

print(response.status_code)

print(response.json())

