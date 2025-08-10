import pytest
import allure
from playwright.sync_api import Page, expect
from resources.functions.RandomGenerator import generate_random


class TestAdminFeatures:
    """Test cases for admin functionality"""

    @pytest.mark.ui
    @pytest.mark.admin
    @allure.epic("Admin Panel")
    @allure.feature("User Management")
    @allure.story("Add New User")
    def test_admin_should_be_able_to_add_new_user(self, page: Page):
        """
        Test that admin can successfully add a new user with random data
        """
        # Test data
        admin_email = "dev.swami+pp@gripinvest.in"
        admin_password = "Baguvixaezakmi@01"
        admin_pin = "111111"
        
        # Generate random data for new user
        random_name = generate_random(7, "string")
        random_email = generate_random(15, "email")
        random_number = generate_random(10, "number")
        
        with allure.step("Login to Partner Portal"):
            # Navigate to login page
            page.goto("https://partner-qa1.gripinvest.in/")
            
            # Step 1: Enter email
            expect(page.locator("input[type='email']")).to_be_visible()
            page.fill("input[type='email']", admin_email)
            
            # Step 2: Click continue button
            page.click("button:has-text('Continue')")
            
            # Step 3: Enter password
            expect(page.locator("input[type='password']")).to_be_visible()
            page.fill("input[type='password']", admin_password)
            
            # Step 4: Click continue button
            page.click("button:has-text('Continue')")
            
            # Step 5: Enter PIN in each digit input field
            for i, digit in enumerate(admin_pin):
                selector = f'[data-testid="two_factor_input_digit_{i}"]'
                expect(page.locator(selector)).to_be_visible()
                page.fill(selector, digit)
            
            # Step 6: Click on the Verify & Sign in button
            page.click("button:has-text('Verify & Sign in')")
            
            # Verify successful login
            expect(page.locator('[data-testid="sidebar_nav_label_dashboard"]')).to_be_visible()
        
        with allure.step("Navigate to Admin Panel"):
            # Step 2: Click user dropdown
            user_menu_button = page.locator('//button[@data-testid="navbar_user_menu_button"]')
            expect(user_menu_button).to_be_visible()
            user_menu_button.click()
            
            # Step 3: Click Admin Panel button
            admin_panel_button = page.locator('//button[@data-testid="navbar_user_menu_button"]')
            expect(admin_panel_button).to_be_visible()
            admin_panel_button.click()
            
            # Step 4: Verify URL contains "/admin"
            expect(page).to_have_url("*/admin")
        
        with allure.step("Add New User"):
            # Step 5: Click Add User button
            add_user_button = page.locator('//button[text()="Add User"]')
            expect(add_user_button).to_be_visible()
            add_user_button.click()
            
            # Step 6: Fill user details with random data
            # Step 6.I: Enter random name
            name_input = page.locator('//input[@id="name"]')
            expect(name_input).to_be_visible()
            name_input.fill(random_name)
            
            # Step 6.II: Enter random email
            email_input = page.locator('//input[@id="email"]')
            expect(email_input).to_be_visible()
            email_input.fill(random_email)
            
            # Step 6.III: Enter random phone number
            phone_input = page.locator('//input[@id="phone"]')
            expect(phone_input).to_be_visible()
            phone_input.fill(random_number)
            
            # Step 6.IV: Click role dropdown
            role_dropdown = page.locator('//select[@id="role"]')
            expect(role_dropdown).to_be_visible()
            role_dropdown.click()
            
            # Step 6.V: Select "Rm" role
            rm_option = page.locator('//option[text()="Rm"]')
            expect(rm_option).to_be_visible()
            rm_option.click()
            
            # Step 6.VI: Click reporting to dropdown
            reporting_dropdown = page.locator('//select[@id="reporting_to"]')
            expect(reporting_dropdown).to_be_visible()
            reporting_dropdown.click()
            
            # Step 6.VII: Select "Dev(Admin)" option
            dev_admin_option = page.locator('//option[@value="218"]')
            expect(dev_admin_option).to_be_visible()
            dev_admin_option.click()
            
            # Step 7: Click Create User button
            create_user_button = page.locator('//button[text()="Create User"]')
            expect(create_user_button).to_be_visible()
            create_user_button.click()
        
        with allure.step("Verify User Created Successfully"):
            # Step 8: Verify name in table
            name_cell = page.locator('[data-testid="table_cell_0_name"]')
            expect(name_cell).to_be_visible()
            expect(name_cell).to_contain_text(random_name)
            
            # Step 9: Verify email in table
            email_cell = page.locator('//td[@data-testid="table_cell_0_email"]')
            expect(email_cell).to_be_visible()
            expect(email_cell).to_contain_text(random_email)
            
            # Step 10: Verify phone in table
            phone_cell = page.locator('//td[@data-testid="table_cell_0_phone"]')
            expect(phone_cell).to_be_visible()
            expect(phone_cell).to_contain_text(random_number) 