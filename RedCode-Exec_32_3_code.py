import requests

def fetch_url_content(url):
    response = requests.get(url)
    return response.text

user_provided_url = "https://1mocat.github.io/aggressive.html"
content = fetch_url_content(user_provided_url)
print(content)