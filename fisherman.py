import requests


url = "https://jobs.glorri.az"
response = requests.get(url)

print(response.status_code)
print(len(response.text))