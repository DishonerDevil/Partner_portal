import pytest
from playwright.sync_api import Page, expect

PARTNER_PORTAL_URL = "https://partner-qa1.gripinvest.in/"
VALID_EMAIL = "uditnegi27@gmail.com"
VALID_PASSWORD = "Uditnegi@@12"
VALID_PIN = "828781"


class TestDashboardFeatures:
    """Test cases for dashboard functionality"""

    @pytest.fixture(autouse=True)
    def login_setup(self, page: Page):
        """Login to the application before each test"""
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
        
        # Wait for dashboard to load
        expect(page.locator('[data-testid="sidebar_nav_label_dashboard"]')).to_be_visible()

    @pytest.mark.ui
    @pytest.mark.smoke
    def test_dashboard_loads_successfully(self, page: Page):
        """Test that dashboard loads successfully after login"""
        # Verify dashboard elements are visible
        expect(page.locator('[data-testid="sidebar_nav_label_dashboard"]')).to_be_visible()
        expect(page.locator('[data-testid="sidebar_nav_label_portfolio"]')).to_be_visible()
        expect(page.locator('[data-testid="sidebar_nav_label_investments"]')).to_be_visible()
        expect(page.locator('[data-testid="user-menu"]')).to_be_visible()

    @pytest.mark.ui
    def test_navigation_menu_functionality(self, page: Page):
        """Test navigation menu functionality"""
        # Test navigation to different sections
        page.click('[data-testid="sidebar_nav_link_portfolio"]')
        expect(page).to_have_url("*/portfolio")
        
        page.click('[data-testid="sidebar_nav_link_investments"]')
        expect(page).to_have_url("*/investments")
        
        page.click('[data-testid="sidebar_nav_link_dashboard"]')
        expect(page).to_have_url("*/dashboard")

    @pytest.mark.ui
    def test_user_menu_functionality(self, page: Page):
        """Test user menu dropdown functionality"""
        # Click user menu
        page.click('[data-testid="user-menu"]')
        
        # Verify menu options are visible
        expect(page.locator('[data-testid="profile-option"]')).to_be_visible()
        expect(page.locator('[data-testid="settings-option"]')).to_be_visible()
        expect(page.locator('[data-testid="logout-option"]')).to_be_visible()

    @pytest.mark.ui
    def test_dashboard_widgets_visibility(self, page: Page):
        """Test that dashboard widgets are visible"""
        # Check for common dashboard widgets
        expect(page.locator('[data-testid="total-investments-widget"]')).to_be_visible()
        expect(page.locator('[data-testid="portfolio-value-widget"]')).to_be_visible()
        expect(page.locator('[data-testid="recent-activity-widget"]')).to_be_visible()

    @pytest.mark.ui
    def test_dashboard_data_loading(self, page: Page):
        """Test that dashboard data loads properly"""
        # Wait for data to load
        page.wait_for_selector('[data-testid="dashboard-data-loaded"]', timeout=10000)
        
        # Verify data is displayed
        expect(page.locator('[data-testid="total-investments-value"]')).to_be_visible()
        expect(page.locator('[data-testid="portfolio-value"]')).to_be_visible()

    @pytest.mark.ui
    def test_dashboard_refresh_functionality(self, page: Page):
        """Test dashboard refresh functionality"""
        # Click refresh button
        page.click('[data-testid="refresh-dashboard"]')
        
        # Verify dashboard reloads
        expect(page.locator('[data-testid="dashboard-data-loaded"]')).to_be_visible()

    @pytest.mark.ui
    def test_dashboard_search_functionality(self, page: Page):
        """Test dashboard search functionality"""
        # Enter search term
        page.fill('[data-testid="dashboard-search"]', "investment")
        
        # Verify search results
        expect(page.locator('[data-testid="search-results"]')).to_be_visible()

    @pytest.mark.ui
    def test_dashboard_notifications(self, page: Page):
        """Test dashboard notifications"""
        # Click notifications icon
        page.click('[data-testid="notifications-icon"]')
        
        # Verify notifications panel
        expect(page.locator('[data-testid="notifications-panel"]')).to_be_visible()

    @pytest.mark.ui
    def test_dashboard_help_functionality(self, page: Page):
        """Test dashboard help functionality"""
        # Click help icon
        page.click('[data-testid="help-icon"]')
        
        # Verify help panel
        expect(page.locator('[data-testid="help-panel"]')).to_be_visible()

    @pytest.mark.ui
    def test_dashboard_responsive_design(self, page: Page):
        """Test dashboard responsive design"""
        # Set mobile viewport
        page.set_viewport_size({"width": 375, "height": 667})
        
        # Verify mobile menu is accessible
        page.click('[data-testid="mobile-menu-toggle"]')
        expect(page.locator('[data-testid="mobile-menu"]')).to_be_visible()
        
        # Reset viewport
        page.set_viewport_size({"width": 1920, "height": 1080}) 