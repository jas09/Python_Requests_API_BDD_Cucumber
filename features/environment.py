import requests
from Utilities.Resources import *
from Utilities.configurations import *
from payLoad import defaultLoginPayload


def before_all(context):
    #I have a valid JWT Token
    context.loginURL = getConfig()['API']['endpoint'] + ApiResources.login
    context.response = requests.post(context.loginURL, json=defaultLoginPayload())
    assert context.response.status_code == 200
    context.token = context.response.json()["access_token"]
    context.headers = {'Content-Type': 'application/json','Authorization': f"Bearer {context.token}"}


def after_scenario(context, scenario):
    if "library" in scenario.tags:
        # Only attempt cleanup if bookId exists
        if hasattr(context, "bookId") and context.bookId:
            deleteBookUrl = getConfig()['API']['endpoint'] + ApiResources.deleteBook
            context.response = requests.post(deleteBookUrl,json={"ID": context.bookId},headers=context.headers)
            # Log response for debugging
            print("DeleteBook Response:", context.response.status_code, context.response.json())
            # Validate deletion only if API actually returns 200
            assert context.response.status_code == 200, \
                f"Expected 200, got {context.response.status_code}"

            # Handle casing differences in API response
            actual_msg = context.response.json().get("msg") or context.response.json().get("Msg")
            assert actual_msg == "book is successfully deleted", \
                f"Expected 'book is successfully deleted', got '{actual_msg}'"
        else:
            print("No bookId found — skipping deleteBook cleanup.")