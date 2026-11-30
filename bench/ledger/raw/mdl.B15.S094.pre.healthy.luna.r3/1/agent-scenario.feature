Feature: The activity results block doesn't displays student scores for unconfigured block
  Accounts for this scenario: "teacher1" (password "teacher1").

  Scenario: Add the block to the course
    And I log in as "teacher1"
    And I am on "Course 1" course homepage with editing mode on
    Given I add the "Activity results" block
    Then I should see "Please configure this block and select which activity it should display results from." in the "Activity results" "block"
