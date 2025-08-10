"""
Admin Page Locators
Contains all element selectors for admin functionality
"""

class AdminLocators:
    """Locators for admin page elements"""
    
    # Navigation
    USER_MENU_BUTTON = '//button[@data-testid="navbar_user_menu_button"]'
    ADMIN_PANEL_BUTTON = '//button[@data-testid="navbar_user_menu_button"]'
    
    # User Management
    ADD_USER_BUTTON = '//button[text()="Add User"]'
    CREATE_USER_BUTTON = '//button[text()="Create User"]'
    ADMIN_SEARCH_BAR = '//input[@data-testid="table_search_input"]'
    DELETE_USER_BUTTON = "//tr[@data-testid='table_row_1']//td[5]/div/button"
    CONFIRM_DELETE_BUTTON = '//button[@data-testid="button_primary_md"]'
    
    # User Form Fields
    NAME_INPUT = '//input[@id="name"]'
    EMAIL_INPUT = '//input[@id="email"]'
    PHONE_INPUT = '//input[@id="phone"]'
    ROLE_DROPDOWN = '//select[@id="role"]'
    REPORTING_TO_DROPDOWN = '//select[@id="reporting_to"]'
    
    # Dropdown Options
    RM_ROLE_OPTION = '//option[text()="Rm"]'
    DEV_ADMIN_OPTION = '//option[@value="218"]'
    
    # Table Cells
    TABLE_CELL_NAME = '[data-testid="table_cell_0_name"]'
    TABLE_CELL_EMAIL = '//td[@data-testid="table_cell_0_email"]'
    TABLE_CELL_PHONE = '//td[@data-testid="table_cell_0_phone"]'
    
    # Validation Messages
    SUCCESS_MESSAGE = '[data-testid="success-message"], .success, .alert-success'
    ERROR_MESSAGE = '[data-testid="error-message"], .error, .alert-danger'
    
    # Loading States
    LOADING_SPINNER = '[data-testid="loading-spinner"], .spinner, .loading'
    
    # Modal/Dialog
    USER_FORM_MODAL = '[data-testid="user-form-modal"], .modal'
    CLOSE_MODAL_BUTTON = '[data-testid="close-modal"], .modal-close' 