Feature: Edit quiz page - pagination
  Accounts for this scenario: "teacher1" (password "teacher1").

  Scenario: Teacher can repaginate questions using the move icon
    And I am on the Questions page for "Quiz 1" logged in as teacher1
    Given I click on the "Add" page break icon after question "Question3 text"
    And I click on the "Add" page break icon after question "Question7 text"
    When I move "Question6 text" to "After Question 3" in the quiz by clicking the move icon
    Then I should see "Question1 text" on quiz page "1"
    And I should see "Question2 text" on quiz page "1"
    And I should see "Question3 text" on quiz page "1"
    And I should see "Question6 text" on quiz page "1"
    And I should see "Question4 text" on quiz page "2"
    And I should see "Question5 text" on quiz page "2"
    And I should see "Question7 text" on quiz page "2"
    And I should see "Question8 text" on quiz page "3"
    And I should see "Question9 text" on quiz page "3"
    When I move "Question7 text" to "After Question 9" in the quiz by clicking the move icon
    And I move "Question1 text" to "After Question 9" in the quiz by clicking the move icon
    Then I should see "Question2 text" on quiz page "1"
    And I should see "Question3 text" on quiz page "1"
    And I should see "Question6 text" on quiz page "1"
    And I should see "Question4 text" on quiz page "2"
    And I should see "Question5 text" on quiz page "2"
    And I should see "Question8 text" on quiz page "3"
    And I should see "Question9 text" on quiz page "3"
    And I should see "Question7 text" on quiz page "3"
    And I should see "Question1 text" on quiz page "3"
