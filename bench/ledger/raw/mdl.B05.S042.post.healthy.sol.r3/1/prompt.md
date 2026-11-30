## Scenario

Start at the application address and use the browser. Complete any Background setup, then follow the numbered steps in order. Stop at the first numbered step that fails.

Feature: Edit quiz page - drag-and-drop
  Accounts for this scenario: "teacher1" (password "teacher1").

  Scenario: Re-order questions by clicking on the move icon.
    1. And I log in as "teacher1"
    2. And I am on the Questions page for "Quiz 1"
    3. Then I should see "Question A" on quiz page "1"
    4. And I should see "Question B" on quiz page "1"
    5. And I should see "Question C" on quiz page "2"
    6. When I move "Question A" to "After Question 2" in the quiz by clicking the move icon
    7. Then I should see "Question B" on quiz page "1"
    8. And I should see "Question A" on quiz page "1"
    9. And I should see "Question B" before "Question A" on the edit quiz page
    10. And I should see "Question C" on quiz page "2"
    11. When I move "Question A" to "After Page 2" in the quiz by clicking the move icon
    12. Then I should see "Question B" on quiz page "1"
    13. And I should see "Question A" on quiz page "2"
    14. And I should see "Question C" on quiz page "2"
    15. And I should see "Question A" before "Question C" on the edit quiz page
    16. When I move "Question B" to "After Question 2" in the quiz by clicking the move icon
    17. Then I should see "Question A" on quiz page "1"
    18. And I should see "Question B" on quiz page "1"
    19. And I should see "Question C" on quiz page "1"
    20. And I should see "Question A" before "Question B" on the edit quiz page
    21. And I should see "Question B" before "Question C" on the edit quiz page
    22. When I move "Question B" to "After Page 1" in the quiz by clicking the move icon
    23. Then I should see "Question B" on quiz page "1"
    24. And I should see "Question A" on quiz page "1"
    25. And I should see "Question C" on quiz page "1"
    26. And I should see "Question B" before "Question A" on the edit quiz page
    27. And I should see "Question A" before "Question C" on the edit quiz page
    28. When I click on the "Add" page break icon after question "Question A"
    29. When I open the "Page 2" add to quiz menu
    30. And I choose "a new question" in the open action menu
    31. And I select the "Description" question type
    32. And I click "Add"
    33. Then I should see "Adding a description"
    34. And I set the following fields to these values:
      | Question name | Question D |
      | Question text | Useful info |
    35. And I click "Save changes"
    36. Then I should see "Question B" on quiz page "1"
    37. And I should see "Question A" on quiz page "1"
    38. And I should see "Question C" on quiz page "2"
    39. And I should see "Question D" on quiz page "2"
    40. And I should see "Question B" before "Question A" on the edit quiz page
    41. And I should see "Question C" before "Question D" on the edit quiz page
    42. And "Question B" should have number "1" on the edit quiz page
    43. And "Question A" should have number "2" on the edit quiz page
    44. And "Question C" should have number "3" on the edit quiz page
    45. And "Question D" should have number "i" on the edit quiz page
    46. When I move "Question D" to "After Question 2" in the quiz by clicking the move icon
    47. Then I should see "Question B" on quiz page "1"
    48. And I should see "Question D" on quiz page "1"
    49. And I should see "Question A" on quiz page "1"
    50. And I should see "Question C" on quiz page "2"
    51. And I should see "Question B" before "Question A" on the edit quiz page
    52. And I should see "Question A" before "Question D" on the edit quiz page
    53. And "Question B" should have number "1" on the edit quiz page
    54. And "Question D" should have number "i" on the edit quiz page
    55. And "Question A" should have number "2" on the edit quiz page
    56. And "Question C" should have number "3" on the edit quiz page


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
