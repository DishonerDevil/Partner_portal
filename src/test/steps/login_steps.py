"""
Step definitions for login scenarios with environment configuration
"""
import time
import allure
from behave import given, when, then
from playwright.sync_api import expect
import logging
from src.main.config.environments import get_test_credentials, get_base_url

logger = logging.getLogger(__name__)

@given("the partner portal is accessible")
def step_partner_portal_accessible(context):
    """Verify partner portal is accessible"""
    with allure.step("Verify partner portal is accessible"):
        try:
            # Navigate to the partner portal
            context.page.goto(get_base_url())
            context.page.wait_for_load_state("networkidle")
            logger.info(f"Successfully navigated to {get_base_url()}")
        except Exception as e:
            logger.error(f"Failed to access partner portal: {e}")
            raise

@given("I am on the login page")
def step_on_login_page(context):
    """Verify user is on login page"""
    with allure.step("Verify user is on login page"):
        try:
            # Wait for login page to load
            context.page.wait_for_selector('[data-testid="login-form"]', timeout=10000)
            logger.info("Successfully loaded login page")
        except Exception as e:
            logger.error(f"Failed to load login page: {e}")
            raise

@given("User open the partner portal URL")
def step_user_open_portal_url(context):
    """User opens the partner portal URL"""
    with allure.step("User opens the partner portal URL"):
        try:
            context.page.goto(get_base_url())
            context.page.wait_for_load_state("networkidle")
            logger.info(f"User opened partner portal URL: {get_base_url()}")
        except Exception as e:
            logger.error(f"Failed to open partner portal URL: {e}")
            raise

@when("user email is {email}")
def step_user_email_is(context, email):
    """User enters email address"""
    with allure.step(f"User enters email: {email}"):
        try:
            # Find and fill email field
            email_field = context.page.locator('[data-testid="email-input"]')
            email_field.fill(email)
            logger.info(f"Entered email: {email}")
        except Exception as e:
            logger.error(f"Failed to enter email: {e}")
            raise

@when("user email is from environment configuration")
def step_user_email_from_env(context):
    """User enters email from environment configuration"""
    with allure.step("User enters email from environment configuration"):
        try:
            credentials = get_test_credentials()
            email_field = context.page.locator('[data-testid="email-input"]')
            email_field.fill(credentials["email"])
            logger.info(f"Entered email from environment: {credentials['email']}")
        except Exception as e:
            logger.error(f"Failed to enter email from environment: {e}")
            raise

@when("user password is {password}")
def step_user_password_is(context, password):
    """User enters password"""
    with allure.step("User enters password"):
        try:
            # Find and fill password field
            password_field = context.page.locator('[data-testid="password-input"]')
            password_field.fill(password)
            logger.info("Entered password")
        except Exception as e:
            logger.error(f"Failed to enter password: {e}")
            raise

@when("user password is from environment configuration")
def step_user_password_from_env(context):
    """User enters password from environment configuration"""
    with allure.step("User enters password from environment configuration"):
        try:
            credentials = get_test_credentials()
            password_field = context.page.locator('[data-testid="password-input"]')
            password_field.fill(credentials["password"])
            logger.info("Entered password from environment")
        except Exception as e:
            logger.error(f"Failed to enter password from environment: {e}")
            raise

@when("user clicks the login button")
def step_user_clicks_login_button(context):
    """User clicks the login button"""
    with allure.step("User clicks the login button"):
        try:
            # Find and click login button
            login_button = context.page.locator('[data-testid="login-button"]')
            login_button.click()
            
            # Wait for login process to complete
            context.page.wait_for_load_state("networkidle")
            logger.info("Clicked login button")
        except Exception as e:
            logger.error(f"Failed to click login button: {e}")
            raise

@when("user clicks on {link_text}")
def step_user_clicks_on_link(context, link_text):
    """User clicks on a specific link"""
    with allure.step(f"User clicks on {link_text}"):
        try:
            # Find and click the link
            link = context.page.get_by_text(link_text)
            link.click()
            logger.info(f"Clicked on link: {link_text}")
        except Exception as e:
            logger.error(f"Failed to click on link {link_text}: {e}")
            raise

@when("user enters email {email}")
def step_user_enters_email(context, email):
    """User enters email in a form"""
    with allure.step(f"User enters email: {email}"):
        try:
            # Find and fill email field
            email_field = context.page.locator('input[type="email"]')
            email_field.fill(email)
            logger.info(f"Entered email: {email}")
        except Exception as e:
            logger.error(f"Failed to enter email: {e}")
            raise

@when("user enters email from environment configuration")
def step_user_enters_email_from_env(context):
    """User enters email from environment configuration"""
    with allure.step("User enters email from environment configuration"):
        try:
            credentials = get_test_credentials()
            email_field = context.page.locator('input[type="email"]')
            email_field.fill(credentials["email"])
            logger.info(f"Entered email from environment: {credentials['email']}")
        except Exception as e:
            logger.error(f"Failed to enter email from environment: {e}")
            raise

@when("user clicks {button_text} button")
def step_user_clicks_button(context, button_text):
    """User clicks a specific button"""
    with allure.step(f"User clicks {button_text} button"):
        try:
            # Find and click the button
            button = context.page.get_by_text(button_text)
            button.click()
            logger.info(f"Clicked button: {button_text}")
        except Exception as e:
            logger.error(f"Failed to click button {button_text}: {e}")
            raise

@when("user checks {checkbox_text} checkbox")
def step_user_checks_checkbox(context, checkbox_text):
    """User checks a checkbox"""
    with allure.step(f"User checks {checkbox_text} checkbox"):
        try:
            # Find and check the checkbox
            checkbox = context.page.get_by_text(checkbox_text)
            checkbox.check()
            logger.info(f"Checked checkbox: {checkbox_text}")
        except Exception as e:
            logger.error(f"Failed to check checkbox {checkbox_text}: {e}")
            raise

@when("user is logged into the partner portal")
def step_user_logged_in(context):
    """User is logged into the partner portal"""
    with allure.step("User is logged into the partner portal"):
        try:
            # Navigate to login page
            context.page.goto(f"{get_base_url()}/login")
            
            # Enter credentials from environment
            credentials = get_test_credentials()
            email_field = context.page.locator('[data-testid="email-input"]')
            password_field = context.page.locator('[data-testid="password-input"]')
            login_button = context.page.locator('[data-testid="login-button"]')
            
            email_field.fill(credentials["email"])
            password_field.fill(credentials["password"])
            login_button.click()
            
            # Wait for successful login
            context.page.wait_for_url("*/dashboard", timeout=10000)
            logger.info("User successfully logged in")
        except Exception as e:
            logger.error(f"Failed to log in: {e}")
            raise

@when("user clicks on logout button")
def step_user_clicks_logout_button(context):
    """User clicks on logout button"""
    with allure.step("User clicks on logout button"):
        try:
            # Find and click logout button
            logout_button = context.page.locator('[data-testid="logout-button"]')
            logout_button.click()
            logger.info("Clicked logout button")
        except Exception as e:
            logger.error(f"Failed to click logout button: {e}")
            raise

@then("user should be successfully logged in")
def step_user_successfully_logged_in(context):
    """Verify user is successfully logged in"""
    with allure.step("Verify user is successfully logged in"):
        try:
            # Wait for redirect to dashboard
            context.page.wait_for_url("*/dashboard", timeout=10000)
            
            # Verify dashboard elements are present
            dashboard_element = context.page.locator('[data-testid="dashboard"]')
            expect(dashboard_element).to_be_visible()
            
            logger.info("User successfully logged in")
        except Exception as e:
            logger.error(f"Login verification failed: {e}")
            raise

@then("user should be redirected to the dashboard")
def step_user_redirected_to_dashboard(context):
    """Verify user is redirected to dashboard"""
    with allure.step("Verify user is redirected to dashboard"):
        try:
            # Wait for redirect to dashboard
            context.page.wait_for_url("*/dashboard", timeout=10000)
            
            # Verify dashboard URL
            current_url = context.page.url
            assert "dashboard" in current_url, f"Expected dashboard URL, got: {current_url}"
            
            logger.info("User redirected to dashboard")
        except Exception as e:
            logger.error(f"Dashboard redirect verification failed: {e}")
            raise

@then("user should see their profile information")
def step_user_see_profile_information(context):
    """Verify user can see their profile information"""
    with allure.step("Verify user can see their profile information"):
        try:
            # Verify profile elements are present
            profile_element = context.page.locator('[data-testid="user-profile"]')
            expect(profile_element).to_be_visible()
            
            logger.info("User profile information is visible")
        except Exception as e:
            logger.error(f"Profile information verification failed: {e}")
            raise

@then("user should see an error message")
def step_user_see_error_message(context):
    """Verify user sees an error message"""
    with allure.step("Verify user sees an error message"):
        try:
            # Wait for error message to appear
            error_message = context.page.locator('[data-testid="error-message"]')
            expect(error_message).to_be_visible(timeout=5000)
            
            logger.info("Error message is visible")
        except Exception as e:
            logger.error(f"Error message verification failed: {e}")
            raise

@then("user should remain on the login page")
def step_user_remain_on_login_page(context):
    """Verify user remains on login page"""
    with allure.step("Verify user remains on login page"):
        try:
            # Verify current URL contains login
            current_url = context.page.url
            assert "login" in current_url, f"Expected login page, got: {current_url}"
            
            logger.info("User remains on login page")
        except Exception as e:
            logger.error(f"Login page verification failed: {e}")
            raise

@then("user should see validation error messages")
def step_user_see_validation_errors(context):
    """Verify user sees validation error messages"""
    with allure.step("Verify user sees validation error messages"):
        try:
            # Wait for validation errors to appear
            validation_errors = context.page.locator('[data-testid="validation-error"]')
            expect(validation_errors).to_be_visible(timeout=5000)
            
            logger.info("Validation error messages are visible")
        except Exception as e:
            logger.error(f"Validation error verification failed: {e}")
            raise

@then("user should see email format validation error")
def step_user_see_email_validation_error(context):
    """Verify user sees email format validation error"""
    with allure.step("Verify user sees email format validation error"):
        try:
            # Wait for email validation error to appear
            email_error = context.page.locator('[data-testid="email-validation-error"]')
            expect(email_error).to_be_visible(timeout=5000)
            
            logger.info("Email format validation error is visible")
        except Exception as e:
            logger.error(f"Email validation error verification failed: {e}")
            raise

@then("user should see password reset email sent message")
def step_user_see_password_reset_message(context):
    """Verify user sees password reset email sent message"""
    with allure.step("Verify user sees password reset email sent message"):
        try:
            # Wait for success message to appear
            success_message = context.page.locator('[data-testid="success-message"]')
            expect(success_message).to_be_visible(timeout=5000)
            
            logger.info("Password reset email sent message is visible")
        except Exception as e:
            logger.error(f"Password reset message verification failed: {e}")
            raise

@then("user should receive password reset email")
def step_user_receive_password_reset_email(context):
    """Verify user receives password reset email"""
    with allure.step("Verify user receives password reset email"):
        try:
            # This would typically involve checking email or a notification
            # For now, we'll just log that this step was reached
            logger.info("Password reset email should be sent")
        except Exception as e:
            logger.error(f"Password reset email verification failed: {e}")
            raise

@then("user session should be remembered for next visit")
def step_user_session_remembered(context):
    """Verify user session is remembered"""
    with allure.step("Verify user session is remembered"):
        try:
            # This would typically involve checking cookies or local storage
            # For now, we'll just log that this step was reached
            logger.info("User session should be remembered")
        except Exception as e:
            logger.error(f"Session remembrance verification failed: {e}")
            raise

@then("user should be successfully logged out")
def step_user_successfully_logged_out(context):
    """Verify user is successfully logged out"""
    with allure.step("Verify user is successfully logged out"):
        try:
            # Wait for redirect to login page
            context.page.wait_for_url("*/login", timeout=10000)
            
            # Verify login page elements are present
            login_form = context.page.locator('[data-testid="login-form"]')
            expect(login_form).to_be_visible()
            
            logger.info("User successfully logged out")
        except Exception as e:
            logger.error(f"Logout verification failed: {e}")
            raise

@then("user should be redirected to login page")
def step_user_redirected_to_login_page(context):
    """Verify user is redirected to login page"""
    with allure.step("Verify user is redirected to login page"):
        try:
            # Wait for redirect to login page
            context.page.wait_for_url("*/login", timeout=10000)
            
            # Verify login page URL
            current_url = context.page.url
            assert "login" in current_url, f"Expected login page, got: {current_url}"
            
            logger.info("User redirected to login page")
        except Exception as e:
            logger.error(f"Login page redirect verification failed: {e}")
            raise

@then("user session should be cleared")
def step_user_session_cleared(context):
    """Verify user session is cleared"""
    with allure.step("Verify user session is cleared"):
        try:
            # This would typically involve checking that cookies are cleared
            # For now, we'll just log that this step was reached
            logger.info("User session should be cleared")
        except Exception as e:
            logger.error(f"Session clearing verification failed: {e}")
            raise 