@signup
Feature: Automation Exercise new user signup form
  As a visitor
  I want a signup form on the signup and login page
  So that I can start registering a new account

  Background:
    Given I am on the signup and login page

  @negative @validation @signup
  # JIRA: SCRUM-514 (hash: 6fbe4172) owner: SCRUM-511
  Scenario Outline: Signup does not advance when required fields are empty or blank
    When I submit the signup form with name <name> and email <email>
    Then I should remain on the signup and login page
    And the signup heading "New User Signup!" should be shown
    And I should not be taken to the signup details page

    Examples:
      | name       | email                   |
      | ""         | ""                      |
      | "Jane Doe" | ""                      |
      | ""         | "demo.user@example.com" |
      | "   "      | "   "                   |
