Feature: The logged in user block allows users to view their profile information in on the dashboard
  Accounts for this scenario: "teacher1" (password "teacher1").

  Scenario: View the logged in user block by a user on the dashboard
    And I log in as "teacher1"
    And I turn editing mode on
    When I add the "Logged in user" block
    Then I should see "Teacher One" in the "Logged in user" "block"
