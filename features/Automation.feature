Feature: Verify Library API functionality with JWT Authentication
  As an API tester
  I want to authenticate and manage books
  So that only authorized users can access the Library API

  @login
  Scenario Outline: Login API validation
    When I send a POST request to login with username "<username>" and password "<password>"
    Then the response should have status code <status> and message "<message>"

    Examples:
      | username | password | status | message                        |
      | jas      | 1234     | 200    | access_token                   |
      | jas      | wrong    | 401    | Bad username or password       |
      | unknown  | 1234     | 401    | Bad username or password       |
      | $%^  | 1234     | 401    | Bad username or password       |
      | jas  | &^**     | 401    | Bad username or password       |


  @addbook
  Scenario Outline: Add Book API validation
    Given I prepare book details with categoryCode "<categoryCode>" and bookNumber "<bookNumber>"
    When I send a POST request to Addbook
    Then the response should have status code <status> and message "<message>"

    Examples:
      | categoryCode | bookNumber | status | message               |
      | NOP          | 1234       | 200    | successfully added    |
      | ATA          | 1234       | 409    | Book already exists   |


  @getbook
  Scenario Outline: Get Book API validation
    When I send a GET request to GetBook with <paramType> & "<paramValue>"
    Then the response should have status code <status> and message "<message>"

    Examples:
      | paramType  | paramValue | status | message                          |
      | AuthorName | Azhar      | 200    | Automation Testing Playbook      |
      | AuthorName | Unknown    | 404    | No books found for this author   |
      | ID         | DYNAMIC    | 200    | Automation Testing Playbook      |
      | ID         | XYZ9999    | 404    | Book not found                   |
      | paramType  |            | 400    | Please provide AuthorName or ID  |