Feature: Block accessreview
  Accounts for this scenario: "admin" (password "admin").

  Scenario: View accessreview block on a course
    Given I log in as "admin"
    And I am on "Course 1" course homepage with editing mode on
    When I add the "Accessibility review" block
    Then I should see "Accessibility review"
    And I should see "Your accessibility toolkit needs to be registered."
