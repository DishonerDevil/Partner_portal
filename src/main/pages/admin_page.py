"""
Admin Page Object for Partner Portal
"""
from typing import Optional
from playwright.sync_api import Page, expect
from .base_page import BasePage
from resources.locators.admin_locators import AdminLocators
from resources.functions.RandomGenerator import generate_random
import allure


class AdminPage(BasePage):
    """Admin page object with all admin-related functionality"""
    
    def __init__(self, page: Page):
        super().__init__(page)
        self.locators = AdminLocators()
    
    # ==================== NAVIGATION METHODS ====================
    
    @allure.step("Navigate to admin panel")
    def navigate_to_admin_panel(self) -> None:
        """Navigate to the admin panel"""
        # Click user dropdown
        self.click_element(self.locators.USER_MENU_BUTTON)
        
        # Click Admin Panel button
        self.click_element(self.locators.ADMIN_PANEL_BUTTON)
        
        # Verify URL contains "/admin"
        self.verify_url_contains("/admin")
    
    # ==================== USER MANAGEMENT METHODS ====================
    
    @allure.step("Click Add User button")
    def click_add_user(self) -> None:
        """Click the Add User button"""
        self.click_element(self.locators.ADD_USER_BUTTON)
    
    @allure.step("Fill user form with random data")
    def fill_user_form_with_random_data(self) -> dict:
        """Fill the user form with random data and return the generated data"""
        # Generate random data
        random_name = generate_random(7, "string")
        random_email = generate_random(15, "email")
        random_number = generate_random(10, "number")
        
        # Fill name field
        self.fill_text(self.locators.NAME_INPUT, random_name)
        
        # Fill email field
        self.fill_text(self.locators.EMAIL_INPUT, random_email)
        
        # Fill phone field
        self.fill_text(self.locators.PHONE_INPUT, random_number)
        
        # Select role
        self.click_element(self.locators.ROLE_DROPDOWN)
        self.click_element(self.locators.RM_ROLE_OPTION)
        
        # Select reporting to
        self.click_element(self.locators.REPORTING_TO_DROPDOWN)
        self.click_element(self.locators.DEV_ADMIN_OPTION)
        
        # Return the generated data for verification
        return {
            "name": random_name,
            "email": random_email,
            "phone": random_number
        }
    
    @allure.step("Fill user form with provided data")
    def fill_user_form(self, name: str, email: str, phone: str, role: str = "Rm", reporting_to: str = "218") -> None:
        """Fill the user form with provided data"""
        # Fill name field
        self.fill_text(self.locators.NAME_INPUT, name)
        
        # Fill email field
        self.fill_text(self.locators.EMAIL_INPUT, email)
        
        # Fill phone field
        self.fill_text(self.locators.PHONE_INPUT, phone)
        
        # Select role
        self.click_element(self.locators.ROLE_DROPDOWN)
        role_option = f'//option[text()="{role}"]'
        self.click_element(role_option)
        
        # Select reporting to
        self.click_element(self.locators.REPORTING_TO_DROPDOWN)
        reporting_option = f'//option[@value="{reporting_to}"]'
        self.click_element(reporting_option)
    
    @allure.step("Click Create User button")
    def click_create_user(self) -> None:
        """Click the Create User button"""
        self.click_element(self.locators.CREATE_USER_BUTTON)
    
    # ==================== VERIFICATION METHODS ====================
    
    @allure.step("Verify user created in table")
    def verify_user_in_table(self, name: str, email: str, phone: str) -> None:
        """Verify that the user details are visible in the table"""
        # Verify name in table
        self.verify_element_contains_text(self.locators.TABLE_CELL_NAME, name)
        
        # Verify email in table
        self.verify_element_contains_text(self.locators.TABLE_CELL_EMAIL, email)
        
        # Verify phone in table
        self.verify_element_contains_text(self.locators.TABLE_CELL_PHONE, phone)
    
    @allure.step("Verify success message")
    def verify_success_message(self, expected_message: str = None) -> None:
        """Verify success message is displayed"""
        if expected_message:
            self.verify_element_contains_text(self.locators.SUCCESS_MESSAGE, expected_message)
        else:
            self.verify_element_visible(self.locators.SUCCESS_MESSAGE)
    
    @allure.step("Verify error message")
    def verify_error_message(self, expected_message: str = None) -> None:
        """Verify error message is displayed"""
        if expected_message:
            self.verify_element_contains_text(self.locators.ERROR_MESSAGE, expected_message)
        else:
            self.verify_element_visible(self.locators.ERROR_MESSAGE)
    
    # ==================== COMPLETE FLOW METHODS ====================
    
    @allure.step("Complete add user flow with random data")
    def complete_add_user_flow_with_random_data(self) -> dict:
        """Complete the entire add user flow with random data"""
        # Navigate to admin panel
        self.navigate_to_admin_panel()
        
        # Click Add User
        self.click_add_user()
        
        # Fill form with random data
        user_data = self.fill_user_form_with_random_data()
        
        # Create user
        self.click_create_user()
        
        # Verify user in table
        self.verify_user_in_table(user_data["name"], user_data["email"], user_data["phone"])
        
        return user_data
    
    @allure.step("Complete add user flow with provided data")
    def complete_add_user_flow(self, name: str, email: str, phone: str, role: str = "Rm", reporting_to: str = "218") -> None:
        """Complete the entire add user flow with provided data"""
        # Navigate to admin panel
        self.navigate_to_admin_panel()
        
        # Click Add User
        self.click_add_user()
        
        # Fill form with provided data
        self.fill_user_form(name, email, phone, role, reporting_to)
        
        # Create user
        self.click_create_user()
        
        # Verify user in table
        self.verify_user_in_table(name, email, phone)
    
    # ==================== UTILITY METHODS ====================
    
    @allure.step("Wait for admin panel to load")
    def wait_for_admin_panel_load(self) -> None:
        """Wait for admin panel to load"""
        self.wait_for_element(self.locators.ADD_USER_BUTTON)
    
    @allure.step("Check if on admin panel")
    def is_on_admin_panel(self) -> bool:
        """Check if currently on admin panel"""
        current_url = self.get_current_url()
        return "/admin" in current_url
    
    @allure.step("Get admin panel title")
    def get_admin_panel_title(self) -> str:
        """Get admin panel title"""
        return self.get_page_title() 