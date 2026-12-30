# app health checker
import sys
import time
import urllib.error
import urllib.request

if len(sys.argv) < 2:
    print("Usage: python3 app_health_checker.py http://localhost:4499")
    sys.exit(1)

url = sys.argv[1]
status = None

for i in range(3):
    try:
        response = urllib.request.urlopen(url, timeout=5)
        status = response.status
        break
    except urllib.error.HTTPError as e:
        status = e.code
        break
    except Exception:
        print("try", i + 1, "failed")
        time.sleep(2)

if status is not None and 200 <= status < 400:
    print("App is UP, status code:", status)
else:
    print("App is DOWN, status code:", status)
    sys.exit(1)
