#!/usr/bin/env python3
import requests
import json

url = "http://localhost:5000/solu/stream/chat"

payload = {
    "eid": "test_user",
    "message": "How to check NR cell status",
    "agent": "mcg",
    "llm": "claude-sonnet-4.5",
    "sessionId": None,
    "chatHistory": [
        {
            "question": "How to check NR cell status",
            "answer": "",
            "status": 1,
            "id": ""
        }
    ]
}

print(f"Testing MCG stream endpoint: {url}")
print(f"Payload: {json.dumps(payload, indent=2)}\n")
print("=" * 60)

try:
    response = requests.post(
        url,
        json=payload,
        stream=True,
        timeout=180
    )
    
    print(f"Response status: {response.status_code}\n")
    print("=" * 60)
    print("Streaming response:\n")
    
    for chunk in response.iter_content(chunk_size=100, decode_unicode=True):
        if chunk:
            print(chunk, end='', flush=True)
    
    print(f"\n\n{'=' * 60}")
    print("Stream completed!")
    
except requests.exceptions.ConnectionError as e:
    print(f"❌ Connection error: {e}")
    print("Is the backend server running on port 5000?")
except requests.exceptions.Timeout:
    print(f"❌ Request timeout")
except Exception as e:
    print(f"❌ Error: {e}")
