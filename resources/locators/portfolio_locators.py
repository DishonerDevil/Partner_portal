"""
Portfolio Page Locators
Contains all element selectors for portfolio functionality
"""

class PortfolioLocators:
    """Locators for portfolio page elements"""
    
    # Portfolio overview
    PORTFOLIO_HEADER = '[data-testid="portfolio-header"]'
    PORTFOLIO_SUMMARY = '[data-testid="portfolio-summary"]'
    
    # Portfolio metrics
    TOTAL_VALUE = '[data-testid="total-value"]'
    TOTAL_INVESTMENT = '[data-testid="total-investment"]'
    TOTAL_RETURNS = '[data-testid="total-returns"]'
    RETURN_PERCENTAGE = '[data-testid="return-percentage"]'
    
    # Asset allocation
    ASSET_ALLOCATION_SECTION = '[data-testid="asset-allocation"]'
    ASSET_CARDS = '[data-testid="asset-card"]'
    ASSET_NAME = '[data-testid="asset-name"]'
    ASSET_VALUE = '[data-testid="asset-value"]'
    ASSET_PERCENTAGE = '[data-testid="asset-percentage"]'
    
    # Investment list
    INVESTMENT_LIST = '[data-testid="investment-list"]'
    INVESTMENT_ITEM = '[data-testid="investment-item"]'
    INVESTMENT_NAME = '[data-testid="investment-name"]'
    INVESTMENT_AMOUNT = '[data-testid="investment-amount"]'
    INVESTMENT_DATE = '[data-testid="investment-date"]'
    INVESTMENT_STATUS = '[data-testid="investment-status"]'
    
    # Performance charts
    PERFORMANCE_CHART = '[data-testid="performance-chart"]'
    TIMELINE_FILTER = '[data-testid="timeline-filter"]'
    CHART_LEGEND = '[data-testid="chart-legend"]'
    
    # Actions
    ADD_INVESTMENT_BUTTON = '[data-testid="add-investment-button"]'
    EDIT_INVESTMENT_BUTTON = '[data-testid="edit-investment-button"]'
    DELETE_INVESTMENT_BUTTON = '[data-testid="delete-investment-button"]'
    
    # Filters
    FILTER_SECTION = '[data-testid="filter-section"]'
    ASSET_TYPE_FILTER = '[data-testid="asset-type-filter"]'
    DATE_RANGE_FILTER = '[data-testid="date-range-filter"]'
    STATUS_FILTER = '[data-testid="status-filter"]'
    APPLY_FILTERS_BUTTON = '[data-testid="apply-filters-button"]'
    CLEAR_FILTERS_BUTTON = '[data-testid="clear-filters-button"]'
    
    # Search
    SEARCH_INPUT = '[data-testid="search-input"]'
    SEARCH_BUTTON = '[data-testid="search-button"]'
    
    # Export options
    EXPORT_BUTTON = '[data-testid="export-button"]'
    EXPORT_CSV_OPTION = '[data-testid="export-csv"]'
    EXPORT_PDF_OPTION = '[data-testid="export-pdf"]'
    
    # Pagination
    PAGINATION = '[data-testid="pagination"]'
    ITEMS_PER_PAGE = '[data-testid="items-per-page"]'
    NEXT_PAGE = '[data-testid="next-page"]'
    PREVIOUS_PAGE = '[data-testid="previous-page"]'
    
    # Empty states
    EMPTY_PORTFOLIO = '[data-testid="empty-portfolio"]'
    NO_INVESTMENTS_MESSAGE = '[data-testid="no-investments-message"]'
    START_INVESTING_BUTTON = '[data-testid="start-investing-button"]' 