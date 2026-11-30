Feature: Show system information in the search interface
  Accounts for this scenario: "admin" (password "admin").

  Scenario: Information does not display when left blank
    And I log in as "admin"
    And I search for "toads" using the header global search box
    Then no warning notice is shown on the search results page
