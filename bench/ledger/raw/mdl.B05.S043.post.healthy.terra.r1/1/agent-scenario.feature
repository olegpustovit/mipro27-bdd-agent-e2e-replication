Feature: Edit quiz page - remove questions
  Accounts for this scenario: "teacher1" (password "teacher1").

  Scenario: Delete questions by clicking on the delete icon.
    And I log in as "teacher1"
    And I am on the Questions page for "Quiz 1"
    Then I should see "Question A" on quiz page "1"
    And I should see "Question B" on quiz page "1"
    And I should see "Question C" on quiz page "2"
    And I should see "Total of marks: 3.00"
    And I should see "Questions: 3"
    And I should see "This quiz is open"
    When I delete "Question C" in the quiz by clicking the delete icon
    Then I should see "Question A" on quiz page "1"
    And I should see "Question B" on quiz page "1"
    And I should not see "Question C" on quiz page "2"
    And I should see "Total of marks: 2.00"
    And I should see "Questions: 2"
    When I click on the "Add" page break icon after question "Question A"
    Then I should see "Question B" on quiz page "2"
    And the "Remove" page break icon after question "Question A" should exist
    And I delete "Question A" in the quiz by clicking the delete icon
    Then I should see "Question B" on quiz page "1"
    And I should not see "Page 2"
    And I should not see "Question A" on quiz page "2"
    And the "Remove" page break icon after question "Question B" should not exist
    And I should see "Total of marks: 1.00"
