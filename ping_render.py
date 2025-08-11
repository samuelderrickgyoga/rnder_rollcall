import time
import requests

# Replace with your Render website URL
url = "https://rollcall-system-edic.onrender.com"

while True:
    try:
        r = requests.get(url)
        print(f"[{time.strftime('%Y-%m-%d %H:%M:%S')}] Status: {r.status_code}")
    except Exception as e:
        print(f"[{time.strftime('%Y-%m-%d %H:%M:%S')}] Error: {e}")
    
    # Wait 10 minutes before next ping
    time.sleep(300)
