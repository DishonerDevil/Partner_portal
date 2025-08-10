@login @smoke @ui
Feature: Partner Portal Login
  As a partner user
  I want to be able to login to the partner portal
  So that I can access my account and manage investments

  Background:
    Given the partner portal is accessible
    And I am on the login page

  @valid_login
  Scenario: Verify successful login with valid credentials
    Given User open the partner portal URL
    When user email is from environment configuration
    And user password is from environment configuration
    And user clicks the login button
    Then user should be successfully logged in
    And user should be redirected to the dashboard
    And user should see their profile information

  @invalid_credentials
  Scenario: Verify login failure with invalid credentials
    Given User open the partner portal URL
    When user email is "invalid@example.com"
    And user password is "wrongpassword"
    And user clicks the login button
    Then user should see an error message
    And user should remain on the login page

  @empty_credentials
  Scenario: Verify login validation with empty credentials
    Given User open the partner portal URL
    When user email is ""
    And user password is ""
    And user clicks the login button
    Then user should see validation error messages
    And user should remain on the login page

  @invalid_email_format
  Scenario: Verify login validation with invalid email format
    Given User open the partner portal URL
    When user email is "invalid-email-format"
    And user password is "password123"
    And user clicks the login button
    Then user should see email format validation error
    And user should remain on the login page

  @forgot_password
  Scenario: Verify forgot password functionality
    Given User open the partner portal URL
    When user clicks on "Forgot Password" link
    And user enters email from environment configuration
    And user clicks "Send Reset Link" button
    Then user should see password reset email sent message
    And user should receive password reset email

  @remember_me
  Scenario: Verify remember me functionality
    Given User open the partner portal URL
    When user email is from environment configuration
    And user password is from environment configuration
    And user checks "Remember Me" checkbox
    And user clicks the login button
    Then user should be successfully logged in
    And user session should be remembered for next visit

  @logout
  Scenario: Verify user logout functionality
    Given User is logged into the partner portal
    When user clicks on logout button
    Then user should be successfully logged out
    And user should be redirected to login page
    And user session should be cleared 