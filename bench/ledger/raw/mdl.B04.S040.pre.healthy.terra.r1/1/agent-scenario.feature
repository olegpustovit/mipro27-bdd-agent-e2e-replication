Feature: View activity completion in the assignment activity
  Accounts for this scenario: "teacher1" (password "teacher1"), "student1" (password "student1").

  Scenario: Assign module manual completion button hidden if Show activity completion is set to No
    Given I am on the "Course 1" course page logged in as teacher1
    And I navigate to "Settings" in current page administration
    And I expand all fieldsets
    And I set the field "Show activity completion conditions" to "No"
    And I press "Save and display"
    And "Completion" "button" should not exist in the "Music history" "activity"
    And I log out
    When I am on the "Course 1" course page logged in as "student1"
    Then the manual completion button for "Music history" should not exist
    And I am on the "Music history" "assign activity" page
    And the manual completion button for "Music history" should exist
