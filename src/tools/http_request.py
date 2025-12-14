import requests


class HTTPRequest:

    def __init__(self,
                 url,
                 timeout=10):
        self.url = url
        self.timeout = timeout

    def post(self,
                   **kwargs):
        payload = kwargs
        resp = requests.post(self.url, json=payload)
        resp.raise_for_status()
        data = resp.json()

        return data

    def get(self):
        resp = requests.get(self.url)
        resp.raise_for_status()
        data = resp.json()

        return data
