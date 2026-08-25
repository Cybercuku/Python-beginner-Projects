import requests
user_name = input("ENTER GITHUB USER NAME: ")
response = requests.get(f"https://api.github.com/users/{user_name}")
if response.status_code == 200:
    data = response.json()
    print(data)
    print("NAME:",data["name"])
    print("LOGIN:",data["login"])
    print("FOLLOWERS:",data["followers"])
    print("2FOLLOWING:",data["following"])
    print("PUBLIC REPO:",data["public_repos"])
    print("BIO:",data["bio"])
elif response.status_code == 404:
    print("NOT FOUND!")
else:
    print("ERROR!",response.status_code)