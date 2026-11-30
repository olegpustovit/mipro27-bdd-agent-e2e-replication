## Scenario

Start at the application address and use the browser. Complete any Background setup, then follow the numbered steps in order. Stop at the first numbered step that fails.

Feature: The activity results block doesn't displays student scores for unconfigured block
  Accounts for this scenario: "teacher1" (password "teacher1").

  Scenario: Add the block to the course
    1. And I log in as "teacher1"
    2. And I am on "Course 1" course homepage with editing mode on
    3. Given I add the "Activity results" block
    4. Then I should see "Please configure this block and select which activity it should display results from." in the "Activity results" "block"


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
