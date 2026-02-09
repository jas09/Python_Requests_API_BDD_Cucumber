import requests

response = requests.get('http://127.0.0.1:5000/Library/GetBook',params={'AuthorName':'Azhar'})
response1 = requests.get('http://216.10.245.166/Library/GetBook.php',params={'AuthorName':'Azhar'})
json_response = response.json()
print(type(json_response))
print((json_response[0]['bookNumber']))
assert response.status_code == 200
print(response.headers['Content-Type'])
json_response1 = response1.json()
for actual_book in json_response1:
    if actual_book['isbn'] == 'A9X3D7Q2':
        print(actual_book)
        break

expected_book = {
        "book_name": "Python Programming",
        "isbn": "A9X3D7Q2",
        "aisle": "3121232"
    }
assert actual_book == expected_book