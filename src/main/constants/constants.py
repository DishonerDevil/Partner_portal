"""
Constants for Partner Portal Automation Framework
"""
import os
from pathlib import Path

# Project paths
PROJECT_ROOT = Path(__file__).parent.parent.parent.parent
RESOURCES_PATH = PROJECT_ROOT / "resources"
TEST_DATA_PATH = RESOURCES_PATH / "testdata"
CONFIG_PATH = RESOURCES_PATH / "config"
SCREENSHOTS_PATH = RESOURCES_PATH / "screenshots"
REPORTS_PATH = PROJECT_ROOT / "src" / "test" / "reports"

# Environment configurations
ENVIRONMENTS = {
    'dev': {
        'base_url': 'https://dev-partner.gripinvest.in',
        'api_url': 'https://dev-api.gripinvest.in',
        'timeout': 30000
    },
    'qa': {
        'base_url': 'https://partner-qa1.gripinvest.in',
        'api_url': 'https://partner-qa1.gripinvest.in',
        'timeout': 30000,
        'db_host': 'gi-qa-cluster.cluster-ro-crbrwiuivuyd.ap-south-1.rds.amazonaws.com',
        'db_port': 3306,
        'db_name': 'Grip-QA-Database',
        'db_user': 'gripalpha',
        'db_password': ''
    },
    'staging': {
        'base_url': 'https://staging-partner.gripinvest.in',
        'api_url': 'https://staging-api.gripinvest.in',
        'timeout': 30000
    },
    'prod': {
        'base_url': 'https://partner.gripinvest.in',
        'api_url': 'https://api.gripinvest.in',
        'timeout': 30000
    }
}

# Browser configurations
BROWSERS = {
    'chrome': 'chromium',
    'firefox': 'firefox',
    'safari': 'webkit',
    'edge': 'chromium'
}

# Timeouts
TIMEOUTS = {
    'short': 5000,
    'medium': 10000,
    'long': 30000,
    'very_long': 60000
}

# Test data
TEST_USERS = {
    'admin': {
        'username': 'admin@gripinvest.in',
        'password': 'Admin@123'
    },
    'partner': {
        'username': 'partner@gripinvest.in',
        'password': 'Partner@123'
    },
    'user': {
        'username': 'user@gripinvest.in',
        'password': 'User@123'
    }
}

# API Endpoints
API_ENDPOINTS = {
    'login': '/api/v1/auth/login',
    'logout': '/api/v1/auth/logout',
    'users': '/api/v1/users',
    'assets': '/api/v1/assets',
    'orders': '/api/v1/orders',
    'portfolio': '/api/v1/portfolio',
    'kyc': '/api/v1/kyc'
}

# Database configurations
DATABASE_CONFIG = {
    'mysql': {
        'host': os.getenv('MYSQL_HOST', 'localhost'),
        'port': int(os.getenv('MYSQL_PORT', 3306)),
        'database': os.getenv('MYSQL_DATABASE', 'partner_portal'),
        'username': os.getenv('MYSQL_USERNAME', 'root'),
        'password': os.getenv('MYSQL_PASSWORD', '')
    },
    'postgresql': {
        'host': os.getenv('POSTGRES_HOST', 'localhost'),
        'port': int(os.getenv('POSTGRES_PORT', 5432)),
        'database': os.getenv('POSTGRES_DATABASE', 'partner_portal'),
        'username': os.getenv('POSTGRES_USERNAME', 'postgres'),
        'password': os.getenv('POSTGRES_PASSWORD', '')
    },
    'mongodb': {
        'host': os.getenv('MONGO_HOST', 'localhost'),
        'port': int(os.getenv('MONGO_PORT', 27017)),
        'database': os.getenv('MONGO_DATABASE', 'partner_portal'),
        'username': os.getenv('MONGO_USERNAME', ''),
        'password': os.getenv('MONGO_PASSWORD', '')
    }
}

# Test categories
TEST_CATEGORIES = {
    'smoke': 'Smoke tests for critical functionality',
    'regression': 'Regression tests for all features',
    'api': 'API testing',
    'ui': 'User interface testing',
    'mobile': 'Mobile responsive testing',
    'performance': 'Performance testing',
    'security': 'Security testing'
}

# File paths for test data
TEST_DATA_FILES = {
    'users': TEST_DATA_PATH / 'users.json',
    'assets': TEST_DATA_PATH / 'assets.json',
    'orders': TEST_DATA_PATH / 'orders.json',
    'kyc_documents': TEST_DATA_PATH / 'kyc' / 'documents',
    'screenshots': SCREENSHOTS_PATH,
    'reports': REPORTS_PATH
}

# Email configurations
EMAIL_CONFIG = {
    'smtp_server': os.getenv('SMTP_SERVER', 'smtp.gmail.com'),
    'smtp_port': int(os.getenv('SMTP_PORT', 587)),
    'username': os.getenv('EMAIL_USERNAME', ''),
    'password': os.getenv('EMAIL_PASSWORD', ''),
    'from_email': os.getenv('FROM_EMAIL', 'automation@gripinvest.in'),
    'to_email': os.getenv('TO_EMAIL', 'qa@gripinvest.in')
}

# Reporting configurations
REPORT_CONFIG = {
    'html_report': True,
    'json_report': True,
    'allure_report': True,
    'screenshot_on_failure': True,
    'video_on_failure': True,
    'console_logs': True
}

# Wait conditions
WAIT_CONDITIONS = {
    'visible': 'visible',
    'hidden': 'hidden',
    'attached': 'attached',
    'detached': 'detached',
    'enabled': 'enabled',
    'disabled': 'disabled'
}

# Common selectors
SELECTORS = {
    'loading_spinner': '[data-testid="loading-spinner"]',
    'error_message': '[data-testid="error-message"]',
    'success_message': '[data-testid="success-message"]',
    'modal_overlay': '[data-testid="modal-overlay"]',
    'close_button': '[data-testid="close-button"]'
}

# Test execution modes
EXECUTION_MODES = {
    'sequential': 'Run tests sequentially',
    'parallel': 'Run tests in parallel',
    'distributed': 'Run tests on multiple machines'
}

# Browser capabilities
BROWSER_CAPABILITIES = {
    'chrome': {
        'browserName': 'chrome',
        'platform': 'ANY',
        'javascriptEnabled': True
    },
    'firefox': {
        'browserName': 'firefox',
        'platform': 'ANY',
        'javascriptEnabled': True
    },
    'safari': {
        'browserName': 'safari',
        'platform': 'ANY',
        'javascriptEnabled': True
    }
} 

