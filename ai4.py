import requests

# Replace with your API key
API_KEY = "YOUR_OPENROUTER_API_KEY"

url = "https://openrouter.ai/api/v1/chat/completions"

headers = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json"
}

data = {
    "model": "openai/gpt-4o-mini",
    "messages": [
        {
            "role": "user",
            "content": "Write a Python hello world program."
        }
    ]
}

try:
    response = requests.post(url, headers=headers, json=data)

    if response.status_code == 200:
        result = response.json()
        print("\nAI Response:\n")
        print(result["choices"][0]["message"]["content"])
    else:
        print("Error:", response.status_code)
        print(response.text)

except Exception as e:
    print("Request failed:", e)