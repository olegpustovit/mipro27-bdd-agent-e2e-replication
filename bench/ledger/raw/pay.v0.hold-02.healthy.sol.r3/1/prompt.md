## Scenario

Start at the application address and use the browser. Complete any Background setup, then follow the numbered steps in order. Stop at the first numbered step that fails.

Feature: Sign up

  Scenario: A newly signed-up user can sign in and is greeted by onboarding
    1. Given the visitor is on the Sign Up page
    2. When the visitor signs up with first name "Avery", last name "Lane", username "Avery_Lane", password "s3cret" and confirmation "s3cret"
    3. And the visitor signs in as "Avery_Lane" with password "s3cret"
    # TARGETED STEP
    4. Then the "Get Started with Real World App" dialog is shown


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
