import requests

#response=requests.get("https://jsonplaceholder.typicode.com/posts")

#print(response.json())

data={
    "title": "python Basics",
    "author": "Ram"
}

response=requests.post("https://jsonplaceholder.typicode.com/posts",json=data)

print(response.json())