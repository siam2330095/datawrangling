import requests

username = input("Enter the username: ")


url = "https://jsonplaceholder.typicode.com/users"
response = requests.get(url)
data = response.json()
#print(data)
found = False
user_id = None

for user in data:
    if user['username'] == username:
        found = True
        user_id = user['id']
#print(user_id)
if found == False:
    print("User Not Found")
else:
    print(f"{username} Found, and the user id: {user_id}")
    url = "https://jsonplaceholder.typicode.com/posts"
    response = requests.get(url)
    data = response.json() 
    #print(data) 
    for post in data:
        if post['userId'] == user_id:
            print(post['title']) 
            #print("body part")
            print(post['body'])