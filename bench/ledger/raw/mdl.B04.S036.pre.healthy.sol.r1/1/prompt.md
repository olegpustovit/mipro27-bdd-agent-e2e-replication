## Scenario

Start at the application address and use the browser. Complete any Background setup, then follow the numbered steps in order. Stop at the first numbered step that fails.

Feature: Allow teachers to edit the visibility of completion conditions in a course
  Accounts for this scenario: "teacher1" (password "teacher1").

  Scenario: Completion condition displaying for manual and auto completion
    1. Given I log in as "teacher1"
    2. When I am on "Course 1" course homepage
    3. Then "Test choice manual" should have the "Mark as done" completion condition
    4. And I follow "Test choice manual"
    5. And the manual completion button for "Test choice manual" should be disabled
    6. And I am on "Course 1" course homepage
    7. And "Test choice auto" should have the "Make a choice" completion condition
    8. And I follow "Test choice auto"
    9. And "Test choice auto" should have the "Make a choice" completion condition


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
