## Scenario

Start at the application address and use the browser. Complete any Background setup, then follow the numbered steps in order. Stop at the first numbered step that fails.

Feature: Searching for people when starting a transaction

  Scenario: Searching by first name brings the matching person to the top
    1. Given Ted Parisian is signed in as "Heath93" with password "s3cret"
    2. And Ted clicks "New" in the top bar
    3. And the people list shows "Kristian Bradtke" first
    4. When Ted types "Ruthie" into the "Search..." box
    # TARGETED STEP
    5. Then the first person in the list is "Ruthie Prosacco"


## Application address

http://payment.test:3000/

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
