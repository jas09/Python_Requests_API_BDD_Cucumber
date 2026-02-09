Feature: Verify if Books are added and deleted using Library API
  As an API tester
  I want to authenticate and then add/delete books
  So that I can verify secure Library API functionality

  Background:
    Given I have a valid JWT Token

  @library
  Scenario: Verify Add Book API functionality
    Given The Book details which needs to be added to Library
    When We execute the AddBook PostAPI method
    Then Book is successfully added
    And status code of response should be 200

  @library
  Scenario Outline: Verify Add Book API functionality
    Given The Book details with <categoryCode> and <bookNumber>
    When We execute the AddBook PostAPI method
    Then Book is successfully added
    And status code of response should be 200
    Examples:
      |categoryCode  |  bookNumber |
      | TRD | 22541 |
      | TAB | 8854 |
      | HPC | 5524 |