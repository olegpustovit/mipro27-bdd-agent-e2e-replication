Feature: Allow teachers to edit the visibility of completion conditions in a course
  Accounts for this scenario: "teacher1" (password "teacher1").

  Scenario: Completion condition displaying setting can be disabled at course level
    Given I log in as "teacher1"
    And I am on "Course 1" course homepage with editing mode on
    And I navigate to "Settings" in current page administration
    When I set the following fields to these values:
      | Show activity completion conditions | No |
    And I click on "Save and display" "button"
    And there should be no completion information shown for "Test choice auto"
    And I follow "Test choice auto"
    Then "Test choice auto" should have the "Make a choice" completion condition
    And I am on "Course 1" course homepage
    And the manual completion button for "Test choice manual" should not exist
    And I follow "Test choice manual"
    And the manual completion button for "Test choice manual" should be disabled
