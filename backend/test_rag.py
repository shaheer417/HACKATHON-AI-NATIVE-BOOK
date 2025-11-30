import requests
import json

url = "http://localhost:8000/api/chat"
payload = {
    "message": "What is Physical AI?",
    "session_id": "test-session-123",
    "chat_history": []
}
headers = {"Content-Type": "application/json"}

try:
    print(f"Sending request to {url}...")
    response = requests.post(url, json=payload, headers=headers)
    
    if response.status_code == 200:
        data = response.json()
        print("\n✅ SUCCESS!")
        print(f"Answer: {data['response']}")
        print(f"Sources: {[s['header'] for s in data['sources']]}")
    else:
        print(f"\n❌ FAILED: {response.status_code}")
        print(response.text)
except Exception as e:
    print(f"\n❌ ERROR: {e}")
