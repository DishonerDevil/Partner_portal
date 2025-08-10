"""
Login Page Locators
Contains all element selectors for login functionality
"""

class LoginLocators:
    """Locators for login page elements"""
    
    # Email step
    EMAIL_INPUT = "input[type='email']"
    CONTINUE_BUTTON = "button:has-text('Continue')"
    
    # Password step
    PASSWORD_INPUT = "input[type='password']"
    
    # PIN step
    PIN_INPUT_BASE = '[data-testid="two_factor_input_digit_{}"]'
    VERIFY_SIGNIN_BUTTON = "button:has-text('Verify & Sign in')"
    RESEND_PIN_BUTTON = "button:has-text('Resend PIN')"
    
    # Validation messages
    ERROR_MESSAGE = "[role='alert'], .error, .alert, [data-testid*='error'], [class*='error']"
    
    # Dashboard elements (after successful login)
    DASHBOARD_SIDEBAR = '[data-testid="sidebar_nav_label_dashboard"]'
    
    # Logout elements
    USER_MENU = '[data-testid="user-menu"]'
    LOGOUT_BUTTON = 'button:has-text("Logout")'
    LOGOUT_LINK = 'a:has-text("Logout")'
    LOGOUT_OPTION = '[data-testid="logout-option"]'
    SIGN_OUT_BUTTON = 'button:has-text("Sign out")'
    
    # Remember me checkbox (if available)
    REMEMBER_ME_CHECKBOX = "input[type='checkbox']"
    
    # Forgot password link (if available)
    FORGOT_PASSWORD_LINK = "text=Forgot Password"
    
    @staticmethod
    def get_pin_input_selector(index: int) -> str:
        """Get PIN input selector for specific digit position"""
        return LoginLocators.PIN_INPUT_BASE.format(index) 