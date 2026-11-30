Feature: View activity completion in the assignment activity
  Accounts for this scenario: "teacher1" (password "teacher1"), "student1" (password "student1").

  Scenario: A student can manually mark the assign activity as done but a teacher cannot
    Given I am on the "Music history" "assign activity" page logged in as teacher1
    And the manual completion button for "Music history" should be disabled
    And I log out
    And I am on the "Music history" "assign activity" page logged in as student1
    Then the manual completion button of "Music history" is displayed as "Mark as done"
    And I toggle the manual completion state of "Music history"
    And the manual completion button of "Music history" is displayed as "Done"
