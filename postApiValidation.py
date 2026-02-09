import requests
from payLoad import *
from Utilities.configurations import *
from Utilities.Resources import *

headers = {'Content-Type':'application/json'}
addBookUrl = getConfig()['API']['endpoint']+ ApiResources.addBook
deleteBookUrl = getConfig()['API']['endpoint']+ ApiResources.deleteBook
getBookByName = getConfig()['API']['endpoint']+ ApiResources.getByName
query = 'select * from Books'
addBook_response = requests.post(addBookUrl,json=buildPayloadFromDB(query),headers=headers)
print(addBook_response.json())
response_json = addBook_response.json()
bookId = response_json["ID"]
print(bookId)
assert response_json["Msg"] == "successfully added"


deleteBook_response = requests.post(deleteBookUrl,json={
  "ID": bookId
},headers=headers)

assert deleteBook_response.status_code == 200
print(deleteBook_response.json())
assert deleteBook_response.json()["msg"] == "book is successfully deleted"

getBookByNameResponse = requests.get(getBookByName,params={'AuthorName':'Azhar'},headers=headers)
print(getBookByNameResponse.json())