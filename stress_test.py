import threading
import requests
import time
import sys

# Force UTF-8 encoding just in case, but we also removed the emojis for safety
sys.stdout.reconfigure(encoding='utf-8')

def send_request(request_id):
    try:
        start = time.time()
        # Ensure this URL matches your container (localhost:80)
        response = requests.post(
            "http://localhost:80/predict",
            json={"input": [5.1, 3.5, 1.4, 0.2]},
            timeout=5
        )
        duration = time.time() - start
        # Replaced emoji with simple text
        print(f"req {request_id}: Status {response.status_code} ({duration:.2f}s)")
    except Exception as e:
        print(f"req {request_id}: FAILED - {e}")

# REPLACED EMOJI HERE
print("[START] Launching 50 simultaneous requests...")

threads = []
for i in range(50):
    t = threading.Thread(target=send_request, args=(i,))
    threads.append(t)
    t.start()

for t in threads:
    t.join()

# REPLACED EMOJI HERE
print("[DONE] Stress Test Complete.")