"""
Dashboard Page Locators
Contains all element selectors for dashboard functionality
"""

class DashboardLocators:
    """Locators for dashboard page elements"""
    
    # Navigation elements
    SIDEBAR_NAV = '[data-testid="sidebar_nav"]'
    DASHBOARD_LINK = '[data-testid="sidebar_nav_label_dashboard"]'
    PORTFOLIO_LINK = '[data-testid="sidebar_nav_label_portfolio"]'
    INVESTMENTS_LINK = '[data-testid="sidebar_nav_label_investments"]'
    REPORTS_LINK = '[data-testid="sidebar_nav_label_reports"]'
    SETTINGS_LINK = '[data-testid="sidebar_nav_label_settings"]'
    
    # Header elements
    HEADER = '[data-testid="header"]'
    USER_PROFILE = '[data-testid="user-profile"]'
    NOTIFICATIONS = '[data-testid="notifications"]'
    SEARCH_BAR = '[data-testid="search-bar"]'
    
    # Dashboard content
    WELCOME_MESSAGE = '[data-testid="welcome-message"]'
    SUMMARY_CARDS = '[data-testid="summary-card"]'
    RECENT_ACTIVITY = '[data-testid="recent-activity"]'
    QUICK_ACTIONS = '[data-testid="quick-actions"]'
    
    # Portfolio summary
    PORTFOLIO_VALUE = '[data-testid="portfolio-value"]'
    TOTAL_INVESTMENT = '[data-testid="total-investment"]'
    TOTAL_RETURNS = '[data-testid="total-returns"]'
    
    # Charts and graphs
    PERFORMANCE_CHART = '[data-testid="performance-chart"]'
    ASSET_ALLOCATION_CHART = '[data-testid="asset-allocation-chart"]'
    
    # Action buttons
    INVEST_NOW_BUTTON = '[data-testid="invest-now-button"]'
    WITHDRAW_BUTTON = '[data-testid="withdraw-button"]'
    TRANSFER_BUTTON = '[data-testid="transfer-button"]'
    
    # Tables
    INVESTMENT_TABLE = '[data-testid="investment-table"]'
    TRANSACTION_TABLE = '[data-testid="transaction-table"]'
    
    # Filters and search
    DATE_FILTER = '[data-testid="date-filter"]'
    ASSET_FILTER = '[data-testid="asset-filter"]'
    STATUS_FILTER = '[data-testid="status-filter"]'
    
    # Pagination
    PAGINATION = '[data-testid="pagination"]'
    NEXT_PAGE = '[data-testid="next-page"]'
    PREVIOUS_PAGE = '[data-testid="previous-page"]'
    
    # Loading states
    LOADING_SPINNER = '[data-testid="loading-spinner"]'
    SKELETON_LOADER = '[data-testid="skeleton-loader"]' 