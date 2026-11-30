## Scenario

Start at the application address and use the browser. Complete any Background setup, then follow the numbered steps in order. Stop at the first numbered step that fails.

Feature: Edit quiz page - remove questions
  Accounts for this scenario: "teacher1" (password "teacher1").

  Scenario: Delete questions by clicking on the delete icon.
    1. And I log in as "teacher1"
    2. And I am on the Questions page for "Quiz 1"
    3. Then I should see "Question A" on quiz page "1"
    4. And I should see "Question B" on quiz page "1"
    5. And I should see "Question C" on quiz page "2"
    6. And I should see "Total of marks: 3.00"
    7. And I should see "Questions: 3"
    8. And I should see "This quiz is open"
    9. When I delete "Question C" in the quiz by clicking the delete icon
    10. Then I should see "Question A" on quiz page "1"
    11. And I should see "Question B" on quiz page "1"
    12. And I should not see "Question C" on quiz page "2"
    13. And I should see "Total of marks: 2.00"
    14. And I should see "Questions: 2"
    15. When I click on the "Add" page break icon after question "Question A"
    16. Then I should see "Question B" on quiz page "2"
    17. And the "Remove" page break icon after question "Question A" should exist
    18. And I delete "Question A" in the quiz by clicking the delete icon
    19. Then I should see "Question B" on quiz page "1"
    20. And I should not see "Page 2"
    21. And I should not see "Question A" on quiz page "2"
    22. And the "Remove" page break icon after question "Question B" should not exist
    23. And I should see "Total of marks: 1.00"


## Application address

http://webserver/

## Glossary

### Payment app

- Everyone is the public transaction feed. Friends is the contacts feed. Mine is the signed-in user's transaction feed.
- A payment sends money. A request asks another person to send money.

### Moodle

- A course is a space for learning materials and activities. An activity is an item within a course, such as an assignment.
- The Dashboard is the user's start page. A block is a panel that can appear on a Moodle page.


## Answer format

Return exactly one JSON object with keys status, failed_step, and reason.
For a pass, use "status":"pass" and "failed_step":null.
For a failure, use "status":"fail" and give the first failing numbered step as an integer or its exact text.
If you cannot determine the result, use "status":"unresolved" and "failed_step":null.
In every case, give a nonempty reason based on what you observed.
