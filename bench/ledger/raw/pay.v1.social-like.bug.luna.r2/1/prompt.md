## Scenario

Start at the application address and use the browser. Complete any Background setup, then follow the numbered steps in order. Stop at the first numbered step that fails.

Feature: Synthetic payment application workflows

  @social-like
  Scenario: Liking a transaction is retained exactly once
    1. Given I am signed in as "Heath93" with password "s3cret"
    2. Then the authenticated home identifies "Heath93"
    3. When I open, from the Everyone feed, the transaction where "Ted Parisian" charged "Lia Rosenbaum" "$204.68" with note "Request: WHjJ4qR2R2 to uBmeaz5pX"
    4. Then the transaction detail heading is visible
    5. And the displayed like count is a number
    6. When I record the displayed like count
    7. And I like the transaction
    8. Then the displayed like count is one greater and Like is disabled
    9. When I reload the current page
    10. Then the displayed like count is one greater and Like is disabled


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
