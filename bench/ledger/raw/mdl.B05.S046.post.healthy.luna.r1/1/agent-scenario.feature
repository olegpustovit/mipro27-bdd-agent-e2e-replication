Feature: Edit quiz page - pagination
  Accounts for this scenario: "teacher1" (password "teacher1"), "student1" (password "student1").

  Scenario: Quiz questions are displayed on specified page when previewed and attempted
    And I am on the Questions page for "Quiz 1" logged in as teacher1
    Given I click on the "Add" page break icon after question "Question3 text"
    And I click on the "Add" page break icon after question "Question7 text"
    And I move "Question1 text" to "After Question 9" in the quiz by clicking the move icon
    And I am on the "Quiz 1" "quiz activity" page
    When I press "Preview quiz"
    Then I should see "Question2 text"
    And I should see "Question3 text"
    And I press "Next page"
    And I should see "Question4 text"
    And I should see "Question5 text"
    And I should see "Question6 text"
    And I should see "Question7 text"
    And I press "Next page"
    And I should see "Question8 text"
    And I should see "Question9 text"
    And I should see "Question1 text"
    When I am on the "Quiz 1" "quiz activity" page logged in as student1
    And I press "Attempt quiz"
    Then I should see "Question2 text"
    And I should see "Question3 text"
    And I press "Next page"
    And I should see "Question4 text"
    And I should see "Question5 text"
    And I should see "Question6 text"
    And I should see "Question7 text"
    And I press "Next page"
    And I should see "Question8 text"
    And I should see "Question9 text"
    And I should see "Question1 text"
