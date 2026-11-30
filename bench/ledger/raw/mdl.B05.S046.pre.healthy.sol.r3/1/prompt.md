## Scenario

Start at the application address and use the browser. Complete any Background setup, then follow the numbered steps in order. Stop at the first numbered step that fails.

Feature: Edit quiz page - pagination
  Accounts for this scenario: "teacher1" (password "teacher1"), "student1" (password "student1").

  Scenario: Quiz questions are displayed on specified page when previewed and attempted
    1. And I am on the Questions page for "Quiz 1" logged in as teacher1
    2. Given I click on the "Add" page break icon after question "Question3 text"
    3. And I click on the "Add" page break icon after question "Question7 text"
    4. And I move "Question1 text" to "After Question 9" in the quiz by clicking the move icon
    5. And I am on the "Quiz 1" "quiz activity" page
    6. When I press "Preview quiz"
    7. Then I should see "Question2 text"
    8. And I should see "Question3 text"
    9. And I press "Next page"
    10. And I should see "Question4 text"
    11. And I should see "Question5 text"
    12. And I should see "Question6 text"
    13. And I should see "Question7 text"
    14. And I press "Next page"
    15. And I should see "Question8 text"
    16. And I should see "Question9 text"
    17. And I should see "Question1 text"
    18. When I am on the "Quiz 1" "quiz activity" page logged in as student1
    19. And I press "Attempt quiz"
    20. Then I should see "Question2 text"
    21. And I should see "Question3 text"
    22. And I press "Next page"
    23. And I should see "Question4 text"
    24. And I should see "Question5 text"
    25. And I should see "Question6 text"
    26. And I should see "Question7 text"
    27. And I press "Next page"
    28. And I should see "Question8 text"
    29. And I should see "Question9 text"
    30. And I should see "Question1 text"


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
