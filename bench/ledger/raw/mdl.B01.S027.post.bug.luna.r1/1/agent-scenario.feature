Feature: Show system information in the search interface
  Accounts for this scenario: "admin" (password "admin").

  Scenario: Information displays when enabled
    And I log in as "admin"
    And I search for "toads" using the header global search box
    Then I should see "The search currently only finds frog-related content" in the warning notice on the search results page
