import urllib.request
import json
import os

url = 'https://pypi.org/pypi/pandas-ta/json'
req = urllib.request.urlopen(url)
data = json.loads(req.read())
wheel_url = data['urls'][0]['url']
print(f"Installing from {wheel_url}")
os.system(f"pip install {wheel_url}")
