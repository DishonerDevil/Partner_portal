import pytest
import allure
from playwright.sync_api import Page, expect
from src.main.pages.login_page import LoginPage
from src.main.pages.admin_page import AdminPage


class TestAdminFeaturesWithPageObject:
    """Test cases for admin functionality using Page Object pattern"""

    @pytest.mark.ui
    @pytest.mark.admin
    @allure.epic("Admin Panel")
    @allure.feature("User Management")
    @allure.story("Add New User with Page Object")
    def test_admin_should_be_able_to_add_new_user_with_page_object(self, page: Page):
        """
        Test that admin can successfully add a new user using Page Object pattern
        """
        # Test data
        admin_email = "dev.swami+pp@gripinvest.in"
        admin_password = "Baguvixaezakmi@01"
        admin_pin = "111111"
        
        # Initialize page objects
        login_page = LoginPage(page)
        admin_page = AdminPage(page)
        
        with allure.step("Login to Partner Portal"):
            # Navigate to login page
            page.goto("https://partner-qa1.gripinvest.in/")
            
            # Complete login flow
            login_page.complete_login_flow(admin_email, admin_password, admin_pin)
            
            # Verify successful login
            login_page.verify_login_successful()
        
        with allure.step("Add new user with random data"):
            # Complete the entire add user flow with random data
            user_data = admin_page.complete_add_user_flow_with_random_data()
            
            # Additional verification
            admin_page.verify_success_message()
            
            # Log the generated data for debugging
            allure.attach(
                f"Generated User Data:\nName: {user_data['name']}\nEmail: {user_data['email']}\nPhone: {user_data['phone']}",
                "Generated User Data",
                allure.attachment_type.TEXT
            )

    @pytest.mark.ui
    @pytest.mark.admin
    @allure.epic("Admin Panel")
    @allure.feature("User Management")
    @allure.story("Add New User with Specific Data")
    def test_admin_should_be_able_to_add_new_user_with_specific_data(self, page: Page):
        """
        Test that admin can successfully add a new user with specific data
        """
        # Test data
        admin_email = "dev.swami+pp@gripinvest.in"
        admin_password = "Baguvixaezakmi@01"
        admin_pin = "111111"
        
        # Specific user data for testing
        test_name = "Test User"
        test_email = "test.user@example.com"
        test_phone = "9876543210"
        
        # Initialize page objects
        login_page = LoginPage(page)
        admin_page = AdminPage(page)
        
        with allure.step("Login to Partner Portal"):
            # Navigate to login page
            page.goto("https://partner-qa1.gripinvest.in/")
            
            # Complete login flow
            login_page.complete_login_flow(admin_email, admin_password, admin_pin)
            
            # Verify successful login
            login_page.verify_login_successful()
        
        with allure.step("Add new user with specific data"):
            # Complete the entire add user flow with specific data
            admin_page.complete_add_user_flow(test_name, test_email, test_phone)
            
            # Additional verification
            admin_page.verify_success_message()

    @pytest.mark.ui
    @pytest.mark.admin
    @allure.epic("Admin Panel")
    @allure.feature("User Management")
    @allure.story("Navigate to Admin Panel")
    def test_admin_should_be_able_to_navigate_to_admin_panel(self, page: Page):
        """
        Test that admin can successfully navigate to the admin panel
        """
        # Test data
        admin_email = "dev.swami+pp@gripinvest.in"
        admin_password = "Baguvixaezakmi@01"
        admin_pin = "111111"
        
        # Initialize page objects
        login_page = LoginPage(page)
        admin_page = AdminPage(page)
        
        with allure.step("Login to Partner Portal"):
            # Navigate to login page
            page.goto("https://partner-qa1.gripinvest.in/")
            
            # Complete login flow
            login_page.complete_login_flow(admin_email, admin_password, admin_pin)
            
            # Verify successful login
            login_page.verify_login_successful()
        
        with allure.step("Navigate to Admin Panel"):
            # Navigate to admin panel
            admin_page.navigate_to_admin_panel()
            
            # Verify we're on admin panel
            assert admin_page.is_on_admin_panel(), "Should be on admin panel"
            
            # Wait for admin panel to load
            admin_page.wait_for_admin_panel_load() 