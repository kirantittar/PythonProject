import requests

class APIClient:

    def get(self, endpoint):
        return requests.get(endpoint)

    def post(self, endpoint, data):
        return requests.post(endpoint, json=data)

    def put(self, endpoint, data):
        return requests.put(endpoint, json=data)

    def delete(self, endpoint):
        return requests.delete(endpoint)