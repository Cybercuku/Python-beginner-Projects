import requests
todo_id = input("enter todo id: ")
response = requests.get(f"https://jsonplaceholder.typicode.com/todos/{todo_id}")
if response.status_code == 200:
    data = response.json()
    print("userID:",data["userId"])
    print("ID:",data["id"])
    print("TITLE",data["title"])
    print("COMPLETED:",data["completed"])
    if data["completed"] == True:
        print("TASK COMPLETED")
    else: 
        print("TASK NOT COMPLETED")
elif response.status_code == 404:
    print("NOT FOUND")
else:
    print("ERROR",response.status_code)
