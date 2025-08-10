@admin @ui
Feature: Admin Panel User Management
  Given User navigates to partner portal

  @smoke
  Scenario: Admin adds a new user with random data
    Given the admin is logged into the partner portal
    When the admin navigates to the admin panel
    And the admin clicks on "Add User" button
    And the admin fills the user form with random data
    And the admin clicks on "Create User" button
    Then the new user should be created successfully
    And the user details should be visible in the table 

  Scenario: Verify no RM can not view Admin Pannel
    Given the rm is logged into the partner portal
    When user clicks "user_menu_button"
    Then user is not able to see "Admin_Pannel_button"

  Scenario: Verify no RM can not view Admin Pannel
    Given the tl is logged into the partner portal
    When user clicks "user_menu_button"
    Then user is not able to see Admin Pannel button

  Scenario: Verify Admin is able to delete another user
    Given admin is logged into the partner portal
    And user navigates to admin panel
    Then user clicks "ADMIN_SEARCH_BAR"
    And user enters "Dev" in "ADMIN_SEARCH_BAR"
    Then user clicks "DELETE_USER_BUTTON"
    Then user clicks "CONFIRM_DELETE_BUTTON"
    And user checks 
