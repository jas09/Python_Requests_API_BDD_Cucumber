Feature: Jira API validation
  As a Jira User
  I want to verify Transitions and Attachment functionality
  So that i can verify Jira API functionality

  Scenario: Jira Session management check - Transitions
    Given I have Jira auth credentials
    When I hit get transitions API of jira
    Then status code of response should be 200

  Scenario: Jira Session management check - Attachment
    Given I have Jira auth credentials
    When I hit post API to attachment file to issue of jira
    Then status code of response should be 200

