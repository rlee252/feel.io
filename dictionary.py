import requests

def get_definition(word):
    url = f"https://en.wikipedia.org/api/rest_v1/page/summary/{word}"

    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    response = requests.get(url, headers=headers)

    if response.status_code == 200:
        return response.json()
    else:
        print("Error:", response.status_code)
        print(response.text)
        return None

def get_related_words_all(word):
    url = f"https://api.datamuse.com/words?ml={word}"

    response = requests.get(url)

    if response.status_code == 200:
        return [item['word'] for item in response.json()]
    else:
        print("Error:", response.status_code)
        print(response.text)
        return None



