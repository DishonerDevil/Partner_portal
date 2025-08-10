import pytest
from playwright.sync_api import Page, expect

PARTNER_PORTAL_URL = "https://partner-qa1.gripinvest.in/"
VALID_EMAIL = "uditnegi27@gmail.com"
VALID_PASSWORD = "Uditnegi@@12"
VALID_PIN = "828781"


class TestPortfolioFeatures:
    """Test cases for portfolio functionality"""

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
    def test_portfolio_page_loads(self, page: Page):
        """Test that portfolio page loads successfully"""
        # Navigate to portfolio page
        page.click('[data-testid="sidebar_nav_link_portfolio"]')
        
        # Verify portfolio page elements
        expect(page).to_have_url("*/portfolio")
        expect(page.locator('[data-testid="portfolio-header"]')).to_be_visible()
        expect(page.locator('[data-testid="portfolio-summary"]')).to_be_visible()

    @pytest.mark.ui
    def test_portfolio_summary_display(self, page: Page):
        """Test portfolio summary information display"""
        # Navigate to portfolio page
        page.click('[data-testid="sidebar_nav_link_portfolio"]')
        
        # Verify portfolio summary elements
        expect(page.locator('[data-testid="total-portfolio-value"]')).to_be_visible()
        expect(page.locator('[data-testid="total-returns"]')).to_be_visible()
        expect(page.locator('[data-testid="return-percentage"]')).to_be_visible()

    @pytest.mark.ui
    def test_portfolio_holdings_list(self, page: Page):
        """Test portfolio holdings list display"""
        # Navigate to portfolio page
        page.click('[data-testid="sidebar_nav_link_portfolio"]')
        
        # Verify holdings list
        expect(page.locator('[data-testid="holdings-list"]')).to_be_visible()
        expect(page.locator('[data-testid="holding-item"]')).to_be_visible()

    @pytest.mark.ui
    def test_portfolio_filtering(self, page: Page):
        """Test portfolio filtering functionality"""
        # Navigate to portfolio page
        page.click('[data-testid="sidebar_nav_link_portfolio"]')
        
        # Apply filter
        page.click('[data-testid="filter-button"]')
        page.click('[data-testid="filter-option-bonds"]')
        
        # Verify filtered results
        expect(page.locator('[data-testid="filtered-holdings"]')).to_be_visible()

    @pytest.mark.ui
    def test_portfolio_sorting(self, page: Page):
        """Test portfolio sorting functionality"""
        # Navigate to portfolio page
        page.click('[data-testid="sidebar_nav_link_portfolio"]')
        
        # Sort by value
        page.click('[data-testid="sort-by-value"]')
        
        # Verify sorting applied
        expect(page.locator('[data-testid="sorted-holdings"]')).to_be_visible()

    @pytest.mark.ui
    def test_portfolio_search(self, page: Page):
        """Test portfolio search functionality"""
        # Navigate to portfolio page
        page.click('[data-testid="sidebar_nav_link_portfolio"]')
        
        # Search for specific holding
        page.fill('[data-testid="portfolio-search"]', "bond")
        
        # Verify search results
        expect(page.locator('[data-testid="search-results"]')).to_be_visible()

    @pytest.mark.ui
    def test_portfolio_charts(self, page: Page):
        """Test portfolio charts display"""
        # Navigate to portfolio page
        page.click('[data-testid="sidebar_nav_link_portfolio"]')
        
        # Verify charts are visible
        expect(page.locator('[data-testid="portfolio-pie-chart"]')).to_be_visible()
        expect(page.locator('[data-testid="portfolio-line-chart"]')).to_be_visible()

    @pytest.mark.ui
    def test_portfolio_export(self, page: Page):
        """Test portfolio export functionality"""
        # Navigate to portfolio page
        page.click('[data-testid="sidebar_nav_link_portfolio"]')
        
        # Click export button
        page.click('[data-testid="export-portfolio"]')
        
        # Verify export options
        expect(page.locator('[data-testid="export-options"]')).to_be_visible()

    @pytest.mark.ui
    def test_portfolio_performance_metrics(self, page: Page):
        """Test portfolio performance metrics display"""
        # Navigate to portfolio page
        page.click('[data-testid="sidebar_nav_link_portfolio"]')
        
        # Verify performance metrics
        expect(page.locator('[data-testid="performance-metrics"]')).to_be_visible()
        expect(page.locator('[data-testid="sharpe-ratio"]')).to_be_visible()
        expect(page.locator('[data-testid="volatility"]')).to_be_visible()

    @pytest.mark.ui
    def test_portfolio_rebalancing(self, page: Page):
        """Test portfolio rebalancing functionality"""
        # Navigate to portfolio page
        page.click('[data-testid="sidebar_nav_link_portfolio"]')
        
        # Click rebalance button
        page.click('[data-testid="rebalance-portfolio"]')
        
        # Verify rebalancing interface
        expect(page.locator('[data-testid="rebalancing-interface"]')).to_be_visible()

    @pytest.mark.ui
    def test_portfolio_historical_data(self, page: Page):
        """Test portfolio historical data display"""
        # Navigate to portfolio page
        page.click('[data-testid="sidebar_nav_link_portfolio"]')
        
        # Click on historical data tab
        page.click('[data-testid="historical-data-tab"]')
        
        # Verify historical data
        expect(page.locator('[data-testid="historical-chart"]')).to_be_visible()
        expect(page.locator('[data-testid="historical-table"]')).to_be_visible()

    @pytest.mark.ui
    def test_portfolio_risk_analysis(self, page: Page):
        """Test portfolio risk analysis"""
        # Navigate to portfolio page
        page.click('[data-testid="sidebar_nav_link_portfolio"]')
        
        # Click on risk analysis tab
        page.click('[data-testid="risk-analysis-tab"]')
        
        # Verify risk metrics
        expect(page.locator('[data-testid="risk-metrics"]')).to_be_visible()
        expect(page.locator('[data-testid="var-calculation"]')).to_be_visible()

    @pytest.mark.ui
    def test_portfolio_comparison(self, page: Page):
        """Test portfolio comparison functionality"""
        # Navigate to portfolio page
        page.click('[data-testid="sidebar_nav_link_portfolio"]')
        
        # Click compare button
        page.click('[data-testid="compare-portfolio"]')
        
        # Verify comparison interface
        expect(page.locator('[data-testid="comparison-interface"]')).to_be_visible()

    @pytest.mark.ui
    def test_portfolio_alerts(self, page: Page):
        """Test portfolio alerts functionality"""
        # Navigate to portfolio page
        page.click('[data-testid="sidebar_nav_link_portfolio"]')
        
        # Click on alerts tab
        page.click('[data-testid="alerts-tab"]')
        
        # Verify alerts interface
        expect(page.locator('[data-testid="alerts-interface"]')).to_be_visible()
        expect(page.locator('[data-testid="set-alert"]')).to_be_visible() 