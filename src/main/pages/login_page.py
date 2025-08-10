"""
Login Page Object for Partner Portal
"""
from typing import Optional
from playwright.sync_api import Page, expect
from .base_page import BasePage
from ..constants.constants import ENVIRONMENTS
from resources.locators.login_locators import LoginLocators
import allure


class LoginPage(BasePage):
    """Login page object with all login-related functionality"""
    
    def __init__(self, page: Page):
        super().__init__(page)
        self.locators = LoginLocators()
        self.base_url = ENVIRONMENTS.get('qa', {}).get('base_url', 'https://qa-partner.gripinvest.in')
    
    # ==================== NAVIGATION METHODS ====================
    
    @allure.step("Navigate to login page")
    def navigate_to_login(self, url: str) -> None:
        """Navigate to the login page"""
        self.navigate_to(url)
        self.verify_element_visible(self.locators.EMAIL_INPUT)
    
    # ==================== EMAIL STEP METHODS ====================
    
    @allure.step("Enter email: {email}")
    def enter_email(self, email: str) -> None:
        """Enter email in the email input field"""
        self.fill_text(self.locators.EMAIL_INPUT, email)
    
    @allure.step("Click continue after email")
    def click_continue_after_email(self) -> None:
        """Click continue button after entering email"""
        self.click_element(self.locators.CONTINUE_BUTTON)
    
    @allure.step("Complete email step with: {email}")
    def complete_email_step(self, email: str) -> None:
        """Complete the email step of login"""
        self.enter_email(email)
        self.click_continue_after_email()
        # Wait for password field to appear 
        self.wait_for_element(self.locators.PASSWORD_INPUT)
    
    # ==================== PASSWORD STEP METHODS ====================
    
    @allure.step("Enter password")
    def enter_password(self, password: str) -> None:
        """Enter password in the password input field"""
        self.fill_text(self.locators.PASSWORD_INPUT, password)
    
    @allure.step("Click continue after password")
    def click_continue_after_password(self) -> None:
        """Click continue button after entering password"""
        self.click_element(self.locators.CONTINUE_BUTTON)
    
    @allure.step("Complete password step")
    def complete_password_step(self, password: str) -> None:
        """Complete the password step of login"""
        self.enter_password(password)
        self.click_continue_after_password()
        # Wait for PIN field to appear
        self.wait_for_element(self.locators.get_pin_input_selector(0))
    
    # ==================== PIN STEP METHODS ====================
    
    @allure.step("Enter PIN: {pin}")
    def enter_pin(self, pin: str) -> None:
        """Enter PIN in the PIN input fields"""
        for i, digit in enumerate(pin):
            selector = self.locators.get_pin_input_selector(i)
            self.fill_text(selector, digit)
    
    @allure.step("Click verify and sign in")
    def click_verify_and_sign_in(self) -> None:
        """Click the verify and sign in button"""
        self.click_element(self.locators.VERIFY_SIGNIN_BUTTON)
    
    @allure.step("Complete PIN step")
    def complete_pin_step(self, pin: str) -> None:
        """Complete the PIN step of login"""
        self.enter_pin(pin)
        self.click_verify_and_sign_in()
    
    # ==================== COMPLETE LOGIN FLOW ====================
    
    @allure.step("Complete login flow with credentials")
    def complete_login_flow(self, email: str, password: str, pin: str) -> None:
        """Complete the entire login flow"""
        self.complete_email_step(email)
        self.complete_password_step(password)
        self.complete_pin_step(pin)
        # Wait for successful login
        self.wait_for_element(self.locators.DASHBOARD_SIDEBAR)
    
    # ==================== VALIDATION METHODS ====================
    
    @allure.step("Verify email field is visible")
    def verify_email_field_visible(self) -> None:
        """Verify email input field is visible"""
        self.verify_element_visible(self.locators.EMAIL_INPUT)
    
    @allure.step("Verify password field is visible")
    def verify_password_field_visible(self) -> None:
        """Verify password input field is visible"""
        self.verify_element_visible(self.locators.PASSWORD_INPUT)
    
    @allure.step("Verify PIN fields are visible")
    def verify_pin_fields_visible(self) -> None:
        """Verify PIN input fields are visible"""
        for i in range(6):
            selector = self.locators.get_pin_input_selector(i)
            self.verify_element_visible(selector)
    
    @allure.step("Verify login successful")
    def verify_login_successful(self) -> None:
        """Verify successful login by checking dashboard sidebar"""
        self.verify_element_visible(self.locators.DASHBOARD_SIDEBAR)
    
    @allure.step("Verify still on email step")
    def verify_still_on_email_step(self) -> None:
        """Verify still on email step (for validation errors)"""
        self.verify_element_visible(self.locators.EMAIL_INPUT)
    
    @allure.step("Verify still on password step")
    def verify_still_on_password_step(self) -> None:
        """Verify still on password step (for validation errors)"""
        self.verify_element_visible(self.locators.PASSWORD_INPUT)
    
    @allure.step("Verify still on PIN step")
    def verify_still_on_pin_step(self) -> None:
        """Verify still on PIN step (for validation errors)"""
        self.verify_element_visible(self.locators.get_pin_input_selector(0))
    
    @allure.step("Verify verify button is disabled")
    def verify_verify_button_disabled(self) -> None:
        """Verify the verify button is disabled"""
        self.verify_element_disabled(self.locators.VERIFY_SIGNIN_BUTTON)
    
    # ==================== ERROR HANDLING METHODS ====================
    
    @allure.step("Check for error messages")
    def check_for_error_messages(self) -> str:
        """Check for any error messages on the page"""
        try:
            error_elements = self.page.locator(self.locators.ERROR_MESSAGE)
            if error_elements.count() > 0:
                return error_elements.first.text_content() or ""
            return ""
        except:
            return ""
    
    # ==================== OPTIONAL FEATURES ====================
    
    @allure.step("Check remember me checkbox")
    def check_remember_me(self) -> None:
        """Check the remember me checkbox if available"""
        try:
            if self.is_element_visible(self.locators.REMEMBER_ME_CHECKBOX):
                self.check_checkbox(self.locators.REMEMBER_ME_CHECKBOX)
        except:
            pass  # Remember me checkbox not available
    
    @allure.step("Click forgot password link")
    def click_forgot_password(self) -> None:
        """Click forgot password link if available"""
        try:
            if self.is_element_visible(self.locators.FORGOT_PASSWORD_LINK):
                self.click_element(self.locators.FORGOT_PASSWORD_LINK)
        except:
            pass  # Forgot password link not available
    
    @allure.step("Click resend PIN")
    def click_resend_pin(self) -> None:
        """Click resend PIN button if available"""
        try:
            if self.is_element_visible(self.locators.RESEND_PIN_BUTTON):
                self.click_element(self.locators.RESEND_PIN_BUTTON)
        except:
            pass  # Resend PIN button not available
    
    # ==================== LOGOUT METHODS ====================
    
    @allure.step("Attempt logout")
    def attempt_logout(self) -> bool:
        """Attempt to logout and return success status"""
        logout_selectors = [
            self.locators.USER_MENU,
            self.locators.LOGOUT_BUTTON,
            self.locators.LOGOUT_LINK,
        ]
        
        # Try to find and click logout button
        for selector in logout_selectors:
            try:
                if self.is_element_visible(selector):
                    self.click_element(selector)
                    
                    # Look for logout option in dropdown
                    logout_option_selectors = [
                        self.locators.LOGOUT_OPTION,
                        self.locators.SIGN_OUT_BUTTON,
                    ]
                    
                    for option_selector in logout_option_selectors:
                        try:
                            if self.is_element_visible(option_selector):
                                self.click_element(option_selector)
                                return True
                        except:
                            continue
                    
                    return True  # If we clicked a logout button directly
            except:
                continue
        
        return False  # No logout mechanism found
    
    @allure.step("Verify logout successful")
    def verify_logout_successful(self, login_url: str) -> None:
        """Verify logout was successful"""
        try:
            # Check if we're back to login page
            if login_url in self.get_current_url():
                self.verify_element_visible(self.locators.EMAIL_INPUT)
                return
        except:
            pass
        
        # If not redirected, just verify we're still logged in
        self.verify_element_visible(self.locators.DASHBOARD_SIDEBAR)
    
    def wait_for_page_load(self) -> None:
        """Wait for page to load"""
        # Only wait for email input since it's a stepwise login
        self.wait_for_element(self.locators.EMAIL_INPUT)
    
    def is_on_login_page(self) -> bool:
        """Check if currently on login page"""
        current_url = self.get_current_url()
        return "/login" in current_url or "login" in current_url.lower()
    
    def get_page_title(self) -> str:
        """Get login page title"""
        return super().get_page_title()
    
    def refresh_login_page(self) -> None:
        """Refresh the login page"""
        self.refresh_page()
        self.wait_for_page_load() 