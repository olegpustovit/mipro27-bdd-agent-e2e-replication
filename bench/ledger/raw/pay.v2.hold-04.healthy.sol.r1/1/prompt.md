## Scenario

Start at the application address and use the browser. Complete any Background setup, then follow the numbered steps in order. Stop at the first numbered step that fails.

Feature: Phone number in user settings

  Scenario: Changing the phone number persists after reload
    1. Given Ted Parisian is signed in as "Heath93" with password "s3cret"
    2. And Ted opens the My Account page
    3. And the Phone Number field shows "398-225-9900"
    4. When Ted replaces the phone number with "555-123-4567"
    5. And Ted clicks "Save"
    6. And Ted reloads the My Account page
    # TARGETED STEP
    7. Then the Phone Number field shows "555-123-4567"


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
