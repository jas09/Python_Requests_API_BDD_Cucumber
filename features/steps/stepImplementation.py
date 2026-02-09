import os
import allure
import requests
from dotenv import load_dotenv
from jinja2.nodes import And
from payLoad import *
from Utilities.configurations import *
from Utilities.Resources import *
from behave import *

@given('The Book details which needs to be added to Library')
def step_impl(context):
    context.addBookUrl = getConfig()['API']['endpoint'] + ApiResources.addBook
    context.payLoad = addBookPayload("ptc","352")

@when('I send a POST request to login with username "{username}" and password "{password}"')
def step_impl(context,username,password):
    context.response = requests.post(context.loginURL,json=loginPayload(username,password))

@when('We execute the AddBook PostAPI method')
def step_impl(context):
    context.response = requests.post(context.addBookUrl,json=context.payLoad,headers=context.headers)

@then('Book is successfully added')
def step_impl(context):
    print(context.response.json())
    context.bookId = context.response.json()["ID"]
    print(context.bookId)
    assert context.response.json()["Msg"] == "successfully added"

@given('The Book details with {categoryCode} and {bookNumber}')
def step_impl(context,categoryCode,bookNumber):
    context.addBookUrl = getConfig()['API']['endpoint'] + ApiResources.addBook
    context.payLoad = addBookPayload(categoryCode,bookNumber)

@given('I prepare book details with categoryCode "{categoryCode}" and bookNumber "{bookNumber}"')
def step_impl(context,categoryCode,bookNumber):
    #categoryCode = categoryCode.strip().replace('"', '')
    #bookNumber = bookNumber.strip().replace('"', '')
    context.addBookUrl = getConfig()['API']['endpoint'] + ApiResources.addBook
    context.payLoad = addBookPayload(categoryCode,bookNumber)

@when('I send a POST request to Addbook')
def step_impl(context):
    context.response = requests.post(context.addBookUrl, json=context.payLoad,headers=context.headers)
    #print(context.response.json())
    # Capture the generated ID if available
    try:
        if "ID" in context.response.json():
            #context.generated_Id = context.addBookPayload["categoryCode"] + context.addBookPayload["bookNumber"]
            context.generated_id = context.response.json()["ID"]
            print("DEBUG: Captured generated ID:", context.generated_id)
    except Exception as e:
        print("DEBUG: Could not parse AddBook response:", e)

@When('I send a GET request to GetBook with {paramType} & {paramValue}')
def step_impl(context,paramType,paramValue):
    context.getBookUrl = getConfig()['API']['endpoint'] + ApiResources.getBook
    paramValue = paramValue.strip('"')
    if paramType == "ID" and paramValue == "DYNAMIC":
        #paramValue = context.generated_Id
        paramValue = getattr(context, "generated_id",None)
        if not paramValue:
            raise AssertionError("No generated_id found in context. Did AddBook run first?")
    params = {}
    if paramType == "AuthorName":
        params["AuthorName"] = paramValue
    elif paramType == "ID":
        params["ID"] = paramValue
    context.response = requests.get(context.getBookUrl,params=params,headers=context.headers)
    print("DEBUG: GET request with params:", params)

@given('I have Jira auth credentials')
def step_impl(context):
    load_dotenv()
    api_key = os.getenv("ATLASSIAN_API_KEY")
    context.se = requests.session()
    context.se.auth = ('azharulla.mohammed1701@gmail.com', api_key)
    context.jira_headers = {"Accept": "application/json", "X-Atlassian-Token": "no-check"}
    context.files = {"file": ("AI_ART_ITA.jpg", open("AI_ART_ITA.jpg", "rb"), "application-type")}


@when('I hit get transitions API of jira')
def step_impl(context):
    context.response = context.se.get(ApiResources.jira_transitions)

#@allure.severity(allure.severity_level.CRITICAL)
@when('I hit post API to attachment file to issue of jira')
def step_impl(context):
    context.response = context.se.post(ApiResources.jira_attachment, headers=context.jira_headers, files=context.files)

@then('status code of response should be {statusCode:d}')
def step_impl(context,statusCode):
    assert context.response.status_code == statusCode

@then('the response should have status code {status:d} and message "{message}"')
def step_impl(context, status, message):
    # Validate status code
    assert context.response.status_code == status, \
        f"Expected status {status}, got {context.response.status_code}"

    #response_json = context.response.json()
    print("Response JSON:", context.response.json())

    # Case 1: Login response (access_token)
    if message == "access_token":
        assert "access_token" in context.response.json(), \
            f"Expected access_token in response: {context.response.json()}"

    # Case 2: Book details response (AuthorName or ID search)
    elif message == "Automation Testing Playbook":
        # Could be a list (AuthorName search) or a dict (ID search)
        if isinstance(context.response.json(), list):
            # AuthorName search returns a list of books
            assert any(b.get("name") == message for b in context.response.json()), \
                f"Expected book {message} in list, got: {context.response.json()}"
        elif isinstance(context.response.json(), dict):
            # ID search returns a single book object
            assert context.response.json().get("book_name") == message, \
                f"Expected book {message} in dict, got: {context.response.json()}"
        else:
            raise AssertionError(f"Unexpected response type for book details: {type(context.response.json())}")

    # Case 3: Error messages (Invalid input, Book not found, etc.)
    else:
        actual_message = context.response.json().get("Msg") or context.response.json().get("msg")
        assert actual_message == message, \
            f"Expected '{message}', got '{actual_message}'"