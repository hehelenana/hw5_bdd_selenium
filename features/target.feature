Feature: Target product color tests for HW5

  Scenario: User can select each product color
    Given I open the Target product page
    When I click each available product color
    Then each color should be selected after clicking