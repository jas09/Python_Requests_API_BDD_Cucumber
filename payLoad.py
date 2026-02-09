from Utilities.configurations import *

def defaultLoginPayload():
    body = {
        'username': "jas1",
        'password': "5678"
    }
    return body

def loginPayload(username,password):
    body = {
        'username': username,
        'password': password
    }
    return body

def addBookPayload(categoryCode,bookNumber):
    body = {
    "name": "Automation Testing Playbook",
    "categoryCode": categoryCode,
    "bookNumber": bookNumber,
    "author": "Azhar"
}
    return body

def buildPayloadFromDB(query):
    newPayLoad = {}
    tp = getQuery(query)
    newPayLoad['name'] = tp[0]
    newPayLoad['categoryCode'] = tp[1]
    newPayLoad['bookNumber'] = tp[2]
    newPayLoad['author'] = tp[3]
    return newPayLoad