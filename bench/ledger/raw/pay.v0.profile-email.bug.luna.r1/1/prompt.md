## Scenario

Start at the application address and use the browser. Complete any Background setup, then follow the numbered steps in order. Stop at the first numbered step that fails.

Feature: Synthetic payment application workflows
  All cases start with a fresh browser and the same synthetic seed.
  Use only the visible application UI. Do not call APIs or inspect app internals.
  Reload or navigate only when a step says so. Do not reload or navigate away on your own to make a missing expected outcome appear.
  UI actions needed to complete the current When are allowed.

  @profile-email
  Scenario: An invalid email cannot be saved
    1. Given I am signed in as "Heath93" with password "s3cret"
    2. Then the authenticated home identifies "Heath93"
    3. When I enter "invalid-email" in the Email field and leave the field
    4. Then the profile form displays email error "Must contain a valid email address"
    5. And the profile Save control is visible and disabled
    6. When I reload the current page
    7. Then my "Email" field is "Santos.Runte65@gmail.com"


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
