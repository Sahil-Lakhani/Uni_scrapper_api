import requests
import time

API_URL = "http://localhost:5000/api/scrape"

print("Starting Rate Limit Verification...")
print("Hitting /api/scrape 6 times to test 5/min limit:")

for i in range(1, 7):
    # Just a small dummy payload
    payload = {
        "courseName": "invalid_course_nonexistent",
        "universityLimit": 1
    }
    
    response = requests.post(API_URL, json=payload)
    print(f"Request {i}: Status {response.status_code}")
    print(f"Response Body: {response.json()}")
    
    if response.status_code == 429:
        print("✅ Correctly received 429 Too Many Requests on request", i)
        break
    elif response.status_code == 200:
        pass
        
    time.sleep(0.5)

print("\nRate Limit Verification completed.")
