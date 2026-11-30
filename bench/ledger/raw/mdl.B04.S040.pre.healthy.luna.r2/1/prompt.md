## Scenario

Start at the application address and use the browser. Complete any Background setup, then follow the numbered steps in order. Stop at the first numbered step that fails.

Feature: View activity completion in the assignment activity
  Accounts for this scenario: "teacher1" (password "teacher1"), "student1" (password "student1").

  Scenario: Assign module manual completion button hidden if Show activity completion is set to No
    1. Given I am on the "Course 1" course page logged in as teacher1
    2. And I navigate to "Settings" in current page administration
    3. And I expand all fieldsets
    4. And I set the field "Show activity completion conditions" to "No"
    5. And I press "Save and display"
    6. And "Completion" "button" should not exist in the "Music history" "activity"
    7. And I log out
    8. When I am on the "Course 1" course page logged in as "student1"
    9. Then the manual completion button for "Music history" should not exist
    10. And I am on the "Music history" "assign activity" page
    11. And the manual completion button for "Music history" should exist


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
