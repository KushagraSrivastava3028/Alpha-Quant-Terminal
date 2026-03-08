import urllib.request
import ssl

ctx = ssl._create_unverified_context()
print("Downloading pandas-ta...")
urllib.request.urlretrieve('https://github.com/twopirllc/pandas-ta/archive/refs/heads/main.zip', 'pandas-ta.zip', context=ctx)
print("Download complete.")
