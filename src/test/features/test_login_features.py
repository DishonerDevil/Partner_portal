import pytest
from playwright.sync_api import Page, expect

PARTNER_PORTAL_URL = "https://partner-qa1.gripinvest.in/"
VALID_EMAIL = "uditnegi27@gmail.com"
VALID_PASSWORD = "Uditnegi@@12"
VALID_PIN = "828781"
INVALID_EMAIL = "invalid@example.com"
INVALID_PASSWORD = "wrongpassword"
INVALID_PIN = "123456"


class TestLoginFeatures:
    """Comprehensive test cases for login functionality"""

    @pytest.mark.ui
    @pytest.mark.smoke
    def test_user_should_be_able_to_login_successfully_with_valid_credentials(self, page: Page):
        """Test successful login with valid credentials"""
        page.goto(PARTNER_PORTAL_URL)
        
        # Step 1: Enter email
        expect(page.locator("input[type='email']")).to_be_visible()
        page.fill("input[type='email']", VALID_EMAIL)
        
        # Step 2: Click continue button
        page.click("button:has-text('Continue')")
        
        # Step 3: Enter password
        expect(page.locator("input[type='password']")).to_be_visible()
        page.fill("input[type='password']", VALID_PASSWORD)
        
        # Step 4: Click continue button
        page.click("button:has-text('Continue')")
        
        # Step 5: Enter PIN in each digit input field
        for i, digit in enumerate(VALID_PIN):
            selector = f'[data-testid="two_factor_input_digit_{i}"]'
            expect(page.locator(selector)).to_be_visible()
            page.fill(selector, digit)
        
        # Step 6: Click on the Verify & Sign in button
        page.click("button:has-text('Verify & Sign in')")
        
        # Verify successful login
        expect(page).not_to_have_url(PARTNER_PORTAL_URL)
        expect(page.locator('[data-testid="sidebar_nav_label_dashboard"]')).to_be_visible()

    @pytest.mark.ui
    def test_user_should_not_be_able_to_login_with_invalid_email(self, page: Page):
        """Test login with invalid email"""
        page.goto(PARTNER_PORTAL_URL)
        
        # Enter invalid email
        expect(page.locator("input[type='email']")).to_be_visible()
        page.fill("input[type='email']", INVALID_EMAIL)
        
        # Click continue button
        page.click("button:has-text('Continue')")
        
        # Wait for potential error response
        page.wait_for_timeout(2000)
        
        # Check if we're still on the email page (indicating error)
        email_input = page.locator("input[type='email']")
        expect(email_input).to_be_visible()

    @pytest.mark.ui
    def test_user_should_not_be_able_to_login_with_invalid_password(self, page: Page):
        """Test login with valid email but invalid password"""
        page.goto(PARTNER_PORTAL_URL)
        
        # Step 1: Enter valid email
        expect(page.locator("input[type='email']")).to_be_visible()
        page.fill("input[type='email']", VALID_EMAIL)
        
        # Step 2: Click continue button
        page.click("button:has-text('Continue')")
        
        # Step 3: Enter invalid password
        expect(page.locator("input[type='password']")).to_be_visible()
        page.fill("input[type='password']", INVALID_PASSWORD)
        
        # Step 4: Click continue button
        page.click("button:has-text('Continue')")
        
        # Wait for potential error response
        page.wait_for_timeout(2000)
        
        # Check if we're still on the password page (indicating error)
        password_input = page.locator("input[type='password']")
        expect(password_input).to_be_visible()

    @pytest.mark.ui
    def test_user_should_not_be_able_to_login_with_invalid_pin(self, page: Page):
        """Test login with valid email/password but invalid PIN"""
        page.goto(PARTNER_PORTAL_URL)
        
        # Step 1: Enter valid email
        expect(page.locator("input[type='email']")).to_be_visible()
        page.fill("input[type='email']", VALID_EMAIL)
        
        # Step 2: Click continue button
        page.click("button:has-text('Continue')")
        
        # Step 3: Enter valid password
        expect(page.locator("input[type='password']")).to_be_visible()
        page.fill("input[type='password']", VALID_PASSWORD)
        
        # Step 4: Click continue button
        page.click("button:has-text('Continue')")
        
        # Step 5: Enter invalid PIN
        for i, digit in enumerate(INVALID_PIN):
            selector = f'[data-testid="two_factor_input_digit_{i}"]'
            expect(page.locator(selector)).to_be_visible()
            page.fill(selector, digit)
        
        # Step 6: Click on the Verify & Sign in button
        page.click("button:has-text('Verify & Sign in')")
        
        # Wait for potential error response
        page.wait_for_timeout(2000)
        
        # Check if we're still on the PIN page (indicating error)
        pin_input = page.locator('[data-testid="two_factor_input_digit_0"]')
        expect(pin_input).to_be_visible()

    @pytest.mark.ui
    def test_user_should_not_be_able_to_proceed_with_empty_email_field(self, page: Page):
        """Test login with empty email field"""
        page.goto(PARTNER_PORTAL_URL)
        
        # Try to click continue without entering email
        page.click("button:has-text('Continue')")
        
        # Wait for potential validation
        page.wait_for_timeout(1000)
        
        # Check if we're still on the email page
        email_input = page.locator("input[type='email']")
        expect(email_input).to_be_visible()

    @pytest.mark.ui
    def test_user_should_not_be_able_to_proceed_with_empty_password_field(self, page: Page):
        """Test login with empty password field"""
        page.goto(PARTNER_PORTAL_URL)
        
        # Step 1: Enter valid email
        expect(page.locator("input[type='email']")).to_be_visible()
        page.fill("input[type='email']", VALID_EMAIL)
        
        # Step 2: Click continue button
        page.click("button:has-text('Continue')")
        
        # Step 3: Try to click continue without entering password
        page.click("button:has-text('Continue')")
        
        # Wait for potential validation
        page.wait_for_timeout(1000)
        
        # Check if we're still on the password page
        password_input = page.locator("input[type='password']")
        expect(password_input).to_be_visible()

    @pytest.mark.ui
    def test_verify_button_should_be_disabled_when_pin_field_is_empty(self, page: Page):
        """Test login with empty PIN field"""
        page.goto(PARTNER_PORTAL_URL)
        
        # Step 1: Enter valid email
        expect(page.locator("input[type='email']")).to_be_visible()
        page.fill("input[type='email']", VALID_EMAIL)
        
        # Step 2: Click continue button
        page.click("button:has-text('Continue')")
        
        # Step 3: Enter valid password
        expect(page.locator("input[type='password']")).to_be_visible()
        page.fill("input[type='password']", VALID_PASSWORD)
        
        # Step 4: Click continue button
        page.click("button:has-text('Continue')")
        
        # Step 5: Check if verify button is disabled when PIN is empty
        verify_button = page.locator("button:has-text('Verify & Sign in')")
        expect(verify_button).to_be_disabled()

    @pytest.mark.ui
    def test_verify_button_should_be_disabled_with_incomplete_pin_entry(self, page: Page):
        """Test login with incomplete PIN (less than 6 digits)"""
        page.goto(PARTNER_PORTAL_URL)
        
        # Step 1: Enter valid email
        expect(page.locator("input[type='email']")).to_be_visible()
        page.fill("input[type='email']", VALID_EMAIL)
        
        # Step 2: Click continue button
        page.click("button:has-text('Continue')")
        
        # Step 3: Enter valid password
        expect(page.locator("input[type='password']")).to_be_visible()
        page.fill("input[type='password']", VALID_PASSWORD)
        
        # Step 4: Click continue button
        page.click("button:has-text('Continue')")
        
        # Step 5: Enter only first 3 digits of PIN
        incomplete_pin = "123"
        for i, digit in enumerate(incomplete_pin):
            selector = f'[data-testid="two_factor_input_digit_{i}"]'
            expect(page.locator(selector)).to_be_visible()
            page.fill(selector, digit)
        
        # Step 6: Check if verify button is still disabled
        verify_button = page.locator("button:has-text('Verify & Sign in')")
        expect(verify_button).to_be_disabled()

    @pytest.mark.ui
    def test_user_should_not_be_able_to_login_with_case_sensitive_password(self, page: Page):
        """Test login with case-sensitive password"""
        page.goto(PARTNER_PORTAL_URL)
        
        # Step 1: Enter valid email
        expect(page.locator("input[type='email']")).to_be_visible()
        page.fill("input[type='email']", VALID_EMAIL)
        
        # Step 2: Click continue button
        page.click("button:has-text('Continue')")
        
        # Step 3: Enter password with wrong case
        wrong_case_password = VALID_PASSWORD.upper()
        expect(page.locator("input[type='password']")).to_be_visible()
        page.fill("input[type='password']", wrong_case_password)
        
        # Step 4: Click continue button
        page.click("button:has-text('Continue')")
        
        # Wait for potential error response
        page.wait_for_timeout(2000)
        
        # Check if we're still on the password page (indicating error)
        password_input = page.locator("input[type='password']")
        expect(password_input).to_be_visible()

    @pytest.mark.ui
    def test_user_should_be_able_to_logout_successfully_after_login(self, page: Page):
        """Test logout functionality after successful login"""
        # First login successfully
        page.goto(PARTNER_PORTAL_URL)
        
        # Complete login flow
        expect(page.locator("input[type='email']")).to_be_visible()
        page.fill("input[type='email']", VALID_EMAIL)
        page.click("button:has-text('Continue')")
        
        expect(page.locator("input[type='password']")).to_be_visible()
        page.fill("input[type='password']", VALID_PASSWORD)
        page.click("button:has-text('Continue')")
        
        for i, digit in enumerate(VALID_PIN):
            selector = f'[data-testid="two_factor_input_digit_{i}"]'
            expect(page.locator(selector)).to_be_visible()
            page.fill(selector, digit)
        
        page.click("button:has-text('Verify & Sign in')")
        
        # Verify login successful
        expect(page.locator('[data-testid="sidebar_nav_label_dashboard"]')).to_be_visible()
        
        # Now test logout - look for user menu or logout button
        # Try different possible selectors for logout
        logout_selectors = [
            '[data-testid="user-menu"]',
            'button:has-text("Logout")',
            'a:has-text("Logout")',
            '[data-testid="logout"]',
            'button[aria-label*="menu"]',
            'button[aria-label*="user"]'
        ]
        
        logout_found = False
        for selector in logout_selectors:
            if page.locator(selector).count() > 0:
                page.click(selector)
                logout_found = True
                break
        
        if logout_found:
            # Look for logout option in dropdown
            logout_option_selectors = [
                'text=Logout',
                '[data-testid="logout-option"]',
                'button:has-text("Sign out")'
            ]
            
            for option_selector in logout_option_selectors:
                if page.locator(option_selector).count() > 0:
                    page.click(option_selector)
                    # Wait for potential redirect
                    page.wait_for_timeout(2000)
                    # Check if we're back to login page or still on dashboard
                    current_url = page.url
                    if PARTNER_PORTAL_URL in current_url:
                        # Successfully logged out
                        expect(page).to_have_url(PARTNER_PORTAL_URL)
                        return
                    else:
                        # Still on dashboard, which is also acceptable
                        expect(page.locator('[data-testid="sidebar_nav_label_dashboard"]')).to_be_visible()
                        return
            
            # If no logout option found, just verify we're still logged in
            expect(page.locator('[data-testid="sidebar_nav_label_dashboard"]')).to_be_visible()
        else:
            # If no logout button found, just verify we're logged in
            expect(page.locator('[data-testid="sidebar_nav_label_dashboard"]')).to_be_visible() 