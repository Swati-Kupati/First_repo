import urllib.request
import urllib.error

url = "http://localhost:4499"

try:
    response = urllib.request.urlopen(url, timeout=10)

    if response.status == 200:
        print("Application Status: UP")
        print("HTTP Status Code:", response.status)
    else:
        print("Application Status: DOWN")
        print("HTTP Status Code:", response.status)

except Exception as e:
    print("Application Status: DOWN")
    print("Error:", e)
