import sys
import requests
import os

if len(sys.argv) < 2:
    print("Usage: python app.py <url>")
    sys.exit(1)

url = sys.argv[1]
if not url.startswith('http'):
    url = 'http://' + url

# адрес иконки
favicon_url = f"{url.rstrip('/')}/favicon.ico"

print(f"Downloading from: {favicon_url}")

try:
    response = requests.get(favicon_url, timeout=10)
    if response.status_code == 200:
        # Сохраняем файл в папку /output
        with open('/output/favicon.ico', 'wb') as f:
            f.write(response.content)
        print("Success! Saved to /output/favicon.ico")
    else:
        print(f"Error: Status code {response.status_code}")
except Exception as e:
    print(f"Error: {e}")
