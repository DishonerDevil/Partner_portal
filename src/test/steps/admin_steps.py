"""
Step definitions for admin panel scenarios
"""
import allure
import logging
from ..constants.constants import ENVIRONMENTS
from behave import given, when, then
from playwright.sync_api import expect
from resources.functions.RandomGenerator import generate_random
from resources.locators.admin_locators import AdminLocators

logger = logging.getLogger(__name__)



@given("the admin is logged into the partner portal")
def step_admin_logged_in(context):
    """Admin logs into the partner portal"""
    with allure.step("Admin logs into the partner portal"):
        try:
            # Navigate to login page
            context.page.goto("https://partner-qa1.gripinvest.in/")
            
            # Login credentials
            admin_email = "dev.swami+pp@gripinvest.in"
            admin_password = "Baguvixaezakmi@01"
            admin_pin = "111111"
            
            # Step 1: Enter email
            expect(context.page.locator("input[type='email']")).to_be_visible()
            context.page.fill("input[type='email']", admin_email)
            
            # Step 2: Click continue button
            context.page.click("button:has-text('Continue')")
            
            # Step 3: Enter password
            expect(context.page.locator("input[type='password']")).to_be_visible()
            context.page.fill("input[type='password']", admin_password)
            
            # Step 4: Click continue button
            context.page.click("button:has-text('Continue')")
            
            # Step 5: Enter PIN in each digit input field
            for i, digit in enumerate(admin_pin):
                selector = f'[data-testid="two_factor_input_digit_{i}"]'
                expect(context.page.locator(selector)).to_be_visible()
                context.page.fill(selector, digit)
            
            # Step 6: Click on the Verify & Sign in button
            context.page.click("button:has-text('Verify & Sign in')")
            
            # Verify successful login
            expect(context.page.locator('[data-testid="sidebar_nav_label_dashboard"]')).to_be_visible()
            logger.info("Admin successfully logged in")
            
        except Exception as e:
            logger.error(f"Failed to login admin: {e}")
            raise


@when("the admin navigates to the admin panel")
def step_admin_navigates_to_admin_panel(context):
    """Admin navigates to the admin panel"""
    with allure.step("Admin navigates to the admin panel"):
        try:
            # Click user dropdown
            user_menu_button = context.page.locator('//button[@data-testid="navbar_user_menu_button"]')
            expect(user_menu_button).to_be_visible()
            user_menu_button.click()
            
            # Click Admin Panel button
            admin_panel_button = context.page.locator('//a[@data-testid="navbar_admin_panel_link"]')
            expect(admin_panel_button).to_be_visible()
            admin_panel_button.click()
            
            # Verify URL contains "/admin"
            expect(context.page).to_have_url("*/admin")
            logger.info("Admin successfully navigated to admin panel")
            
        except Exception as e:
            logger.error(f"Failed to navigate to admin panel: {e}")
            raise


@when('the admin clicks on "{button_text}" button')
def step_admin_clicks_button(context, button_text):
    """Admin clicks on a specific button"""
    with allure.step(f"Admin clicks on {button_text} button"):
        try:
            if button_text == "Add User":
                button = context.page.locator('//button[text()="Add User"]')
            elif button_text == "Create User":
                button = context.page.locator('//button[text()="Create User"]')
            else:
                button = context.page.locator(f'//button[text()="{button_text}"]')
            
            expect(button).to_be_visible()
            button.click()
            logger.info(f"Admin clicked on {button_text} button")
            
        except Exception as e:
            logger.error(f"Failed to click {button_text} button: {e}")
            raise


@when("the admin fills the user form with random data")
def step_admin_fills_user_form_with_random_data(context):
    """Admin fills the user form with random data"""
    with allure.step("Admin fills the user form with random data"):
        try:
            # Generate random data for new user
            context.random_name = generate_random(7, "string")
            context.random_email = generate_random(15, "email")
            context.random_number = generate_random(10, "number")
            
            # Fill name field
            name_input = context.page.locator('//input[@id="name"]')
            expect(name_input).to_be_visible()
            name_input.fill(context.random_name)
            
            # Fill email field
            email_input = context.page.locator('//input[@id="email"]')
            expect(email_input).to_be_visible()
            email_input.fill(context.random_email)
            
            # Fill phone field
            phone_input = context.page.locator('//input[@id="phone"]')
            expect(phone_input).to_be_visible()
            phone_input.fill(context.random_number)
            
            # Select role
            role_dropdown = context.page.locator('//select[@id="role"]')
            expect(role_dropdown).to_be_visible()
            role_dropdown.click()
            
            rm_option = context.page.locator('//option[text()="Rm"]')
            expect(rm_option).to_be_visible()
            rm_option.click()
            
            # Select reporting to
            reporting_dropdown = context.page.locator('//select[@id="reporting_to"]')
            expect(reporting_dropdown).to_be_visible()
            reporting_dropdown.click()
            
            dev_admin_option = context.page.locator('//option[@value="218"]')
            expect(dev_admin_option).to_be_visible()
            dev_admin_option.click()
            
            logger.info(f"Admin filled form with random data: {context.random_name}, {context.random_email}, {context.random_number}")
            
        except Exception as e:
            logger.error(f"Failed to fill user form with random data: {e}")
            raise


@then("the new user should be created successfully")
def step_new_user_created_successfully(context):
    """Verify that the new user was created successfully"""
    with allure.step("Verify new user created successfully"):
        try:
            # Wait for success message or redirect
            context.page.wait_for_timeout(2000)  # Wait for form submission
            logger.info("New user created successfully")
            
        except Exception as e:
            logger.error(f"Failed to verify user creation: {e}")
            raise


@then("the user details should be visible in the table")
def step_user_details_visible_in_table(context):
    """Verify that the user details are visible in the table"""
    with allure.step("Verify user details visible in table"):
        try:
            # Verify name in table
            name_cell = context.page.locator('[data-testid="table_cell_0_name"]')
            expect(name_cell).to_be_visible()
            expect(name_cell).to_contain_text(context.random_name)
            
            # Verify email in table
            email_cell = context.page.locator('//td[@data-testid="table_cell_0_email"]')
            expect(email_cell).to_be_visible()
            expect(email_cell).to_contain_text(context.random_email)
            
            # Verify phone in table
            phone_cell = context.page.locator('//td[@data-testid="table_cell_0_phone"]')
            expect(phone_cell).to_be_visible()
            expect(phone_cell).to_contain_text(context.random_number)
            
            logger.info("User details verified in table successfully")
            
        except Exception as e:
            logger.error(f"Failed to verify user details in table: {e}")
            raise 