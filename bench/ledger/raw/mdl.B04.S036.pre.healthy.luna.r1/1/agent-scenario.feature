Feature: Allow teachers to edit the visibility of completion conditions in a course
  Accounts for this scenario: "teacher1" (password "teacher1").

  Scenario: Completion condition displaying for manual and auto completion
    Given I log in as "teacher1"
    When I am on "Course 1" course homepage
    Then "Test choice manual" should have the "Mark as done" completion condition
    And I follow "Test choice manual"
    And the manual completion button for "Test choice manual" should be disabled
    And I am on "Course 1" course homepage
    And "Test choice auto" should have the "Make a choice" completion condition
    And I follow "Test choice auto"
    And "Test choice auto" should have the "Make a choice" completion condition
