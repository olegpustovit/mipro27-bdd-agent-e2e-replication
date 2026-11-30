## Scenario

Start at the application address and use the browser. Complete any Background setup, then follow the numbered steps in order. Stop at the first numbered step that fails.

Feature: Allow teachers to edit the visibility of completion conditions in a course
  Accounts for this scenario: "teacher1" (password "teacher1").

  Scenario: Completion condition displaying setting can be disabled at course level
    1. Given I log in as "teacher1"
    2. And I am on "Course 1" course homepage with editing mode on
    3. And I navigate to "Settings" in current page administration
    4. When I set the following fields to these values:
      | Show activity completion conditions | No |
    5. And I click on "Save and display" "button"
    6. And there should be no completion information shown for "Test choice auto"
    7. And I follow "Test choice auto"
    8. Then "Test choice auto" should have the "Make a choice" completion condition
    9. And I am on "Course 1" course homepage
    10. And the manual completion button for "Test choice manual" should not exist
    11. And I follow "Test choice manual"
    12. And the manual completion button for "Test choice manual" should be disabled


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
