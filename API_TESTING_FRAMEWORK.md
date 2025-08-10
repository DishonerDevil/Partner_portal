# Partner Portal API Testing Framework

## Table of Contents
1. [Overview](#overview)
2. [Architecture](#architecture)
3. [Components](#components)
4. [Setup and Configuration](#setup-and-configuration)
5. [Usage Examples](#usage-examples)
6. [Test Execution](#test-execution)
7. [Reporting](#reporting)
8. [Best Practices](#best-practices)
9. [Troubleshooting](#troubleshooting)

## Overview

The Partner Portal API Testing Framework is a comprehensive solution for testing REST APIs with integrated UI testing capabilities. Built on top of Python, Playwright, and pytest, it provides a robust foundation for both standalone API testing and integrated UI+API testing scenarios.

### Key Features
- **Comprehensive API Testing**: Full HTTP method support with built-in retry logic
- **Integrated Testing**: Combine UI and API testing in single test scenarios
- **Allure Reporting**: Rich, interactive test reports with detailed API call information
- **Environment Management**: Multi-environment configuration with environment variable overrides
- **Performance Testing**: Built-in performance comparison between UI and API operations
- **Error Handling**: Robust error handling with detailed logging and validation

## Architecture

### Framework Structure
```
src/
├── main/
│   ├── api/                    # API testing components
│   │   ├── __init__.py
│   │   ├── base_api.py         # Base API class with common functionality
│   │   ├── auth_api.py         # Authentication API page object
│   │   └── user_api.py         # User management API page object
│   ├── config/
│   │   └── api_config.py       # API configuration management
│   └── utils/
│       └── api_utils.py        # API utility functions
└── test/
    └── features/
        ├── test_api_features.py        # Pure API test scenarios
        └── test_integrated_features.py # Integrated UI+API test scenarios
```

### Design Patterns
- **Page Object Model**: API endpoints are encapsulated in page objects
- **Base Class Pattern**: Common functionality in BaseAPI class
- **Configuration Management**: Centralized configuration with environment support
- **Builder Pattern**: Endpoint URL building with version management

## Components

### 1. BaseAPI Class (`src/main/api/base_api.py`)

The foundation class providing common API testing functionality.

#### Key Methods

**HTTP Method Wrappers**
```python
def get(self, endpoint: str, params: Dict = None, headers: Dict = None, 
        expected_status: int = 200, **kwargs) -> requests.Response:
    """
    Perform a GET request with automatic retry logic and Allure reporting.
    
    Features:
    - Automatic retry with exponential backoff
    - Allure step reporting for test documentation
    - Request/response logging
    - Status code validation
    - Query parameter support
    """

def post(self, endpoint: str, data: Dict = None, json_data: Dict = None, 
         headers: Dict = None, expected_status: int = 201, **kwargs) -> requests.Response:
    """
    Perform a POST request with support for both form data and JSON payloads.
    
    Features:
    - Dual payload support (form data and JSON)
    - Automatic content-type header management
    - Request body logging and Allure attachment
    - Response validation
    """
```

**Utility Methods**
```python
def set_auth_token(self, token: str, token_type: str = "Bearer") -> None:
    """Set authentication token for subsequent requests."""

def assert_response_contains(self, response: requests.Response, expected_data: Dict) -> None:
    """Assert that response contains expected data with detailed validation."""

def wait_for_condition(self, condition_func, timeout: int = 30, interval: int = 1) -> bool:
    """Wait for a condition to be met (useful for polling APIs)."""
```

#### Features
- **Automatic Retry Logic**: Exponential backoff for failed requests
- **Allure Integration**: Automatic step reporting and request/response attachment
- **Session Management**: Cookie and token persistence across requests
- **Error Handling**: Comprehensive error handling with detailed logging
- **Response Validation**: Built-in response structure validation

### 2. AuthAPI Class (`src/main/api/auth_api.py`)

Authentication-specific API page object for login, logout, and user management.

#### Key Methods

**Authentication Operations**
```python
def login(self, email: str, password: str, expected_status: int = 200) -> Dict[str, Any]:
    """
    Authenticate user with email and password.
    
    Returns:
        Dict containing token and user information
        
    Example:
        response = auth_api.login("user@example.com", "password123")
        token = response["token"]
        user_id = response["user"]["id"]
    """

def logout(self, token: str = None, expected_status: int = 200) -> Dict[str, Any]:
    """
    Logout user and invalidate session token.
    
    Features:
    - Automatic token clearing from session
    - Support for both session and provided tokens
    """

def get_user_profile(self, token: str = None, expected_status: int = 200) -> Dict[str, Any]:
    """
    Retrieve current user's profile information.
    
    Returns:
        Dict containing user profile data
    """
```

**Password Management**
```python
def change_password(self, current_password: str, new_password: str, 
                   token: str = None, expected_status: int = 200) -> Dict[str, Any]:
    """Change user password with validation."""

def request_password_reset(self, email: str, expected_status: int = 200) -> Dict[str, Any]:
    """Request password reset for user account."""

def reset_password(self, reset_token: str, new_password: str, 
                  expected_status: int = 200) -> Dict[str, Any]:
    """Reset password using reset token."""
```

**Two-Factor Authentication**
```python
def send_2fa_code(self, email: str, expected_status: int = 200) -> Dict[str, Any]:
    """Send two-factor authentication code to user."""

def verify_2fa_code(self, email: str, code: str, expected_status: int = 200) -> Dict[str, Any]:
    """Verify two-factor authentication code."""
```

### 3. UserAPI Class (`src/main/api/user_api.py`)

User management API page object for registration, profile management, and user operations.

#### Key Methods

**User Registration**
```python
def register_user(self, user_data: Dict[str, Any], expected_status: int = 201) -> Dict[str, Any]:
    """
    Register a new user account.
    
    Args:
        user_data: Dict containing email, password, and optional profile data
        
    Returns:
        Dict containing user info and authentication token
        
    Example:
        user_data = {
            "email": "newuser@example.com",
            "password": "password123",
            "name": "John Doe",
            "phone": "+1234567890"
        }
        registration = user_api.register_user(user_data)
    """
```

**Profile Management**
```python
def get_user_by_id(self, user_id: str, token: str = None, 
                   expected_status: int = 200) -> Dict[str, Any]:
    """Retrieve user information by user ID."""

def update_user_profile(self, user_id: str, profile_data: Dict[str, Any], 
                       token: str = None, expected_status: int = 200) -> Dict[str, Any]:
    """Update user profile information."""

def get_all_users(self, params: Dict[str, Any] = None, token: str = None, 
                 expected_status: int = 200) -> Dict[str, Any]:
    """Retrieve list of all users (admin function)."""
```

**User Status Management**
```python
def activate_user(self, user_id: str, token: str = None, 
                 expected_status: int = 200) -> Dict[str, Any]:
    """Activate a user account (admin function)."""

def deactivate_user(self, user_id: str, token: str = None, 
                   expected_status: int = 200) -> Dict[str, Any]:
    """Deactivate a user account (admin function)."""

def delete_user(self, user_id: str, token: str = None, 
               expected_status: int = 204) -> None:
    """Delete a user account permanently (admin function)."""
```

### 4. APIConfig Class (`src/main/config/api_config.py`)

Centralized configuration management for API testing.

#### Key Features

**Environment Management**
```python
def __init__(self, environment: Optional[str] = None):
    """
    Initialize API configuration for specified environment.
    
    Args:
        environment: Environment name (qa, staging, prod)
                    If not provided, uses ENV environment variable
    """
```

**Configuration Getters**
```python
def get_base_url(self) -> str:
    """Get API base URL for current environment."""

def get_timeout(self) -> int:
    """Get request timeout in seconds."""

def get_max_retries(self) -> int:
    """Get maximum number of retry attempts."""

def get_default_headers(self) -> Dict[str, str]:
    """Get default headers for API requests."""
```

**Endpoint Builders**
```python
def build_endpoint(self, path: str) -> str:
    """Build full API endpoint URL with version."""

def build_auth_endpoint(self, path: str) -> str:
    """Build authentication API endpoint URL."""

def build_user_endpoint(self, path: str) -> str:
    """Build user management API endpoint URL."""
```

**Environment Variable Overrides**
The configuration system supports environment variable overrides:
- `API_BASE_URL`: Override base URL
- `API_TIMEOUT`: Override request timeout
- `API_MAX_RETRIES`: Override retry attempts
- `API_RETRY_DELAY`: Override retry delay
- `API_CONCURRENT_REQUESTS`: Override concurrent request limit

## Setup and Configuration

### 1. Installation

```bash
# Install dependencies
pip install -r requirements.txt

# Install Playwright browsers
playwright install
```

### 2. Environment Configuration

Create environment-specific configuration:

```python
# Environment configurations in api_config.py
env_configs = {
    'qa': {
        'base_url': 'https://partner-qa1.gripinvest.in',
        'api_version': 'v1',
        'timeout': 30,
        'max_retries': 3
    },
    'staging': {
        'base_url': 'https://partner-staging.gripinvest.in',
        'api_version': 'v1',
        'timeout': 45,
        'max_retries': 2
    },
    'prod': {
        'base_url': 'https://partner.gripinvest.in',
        'api_version': 'v1',
        'timeout': 60,
        'max_retries': 1
    }
}
```

### 3. Environment Variables

Set environment variables for configuration overrides:

```bash
export ENV=qa
export API_BASE_URL=https://custom-api.example.com
export API_TIMEOUT=60
export API_MAX_RETRIES=5
```

## Usage Examples

### 1. Basic API Testing

```python
from src.main.api.auth_api import AuthAPI
from src.main.api.user_api import UserAPI

# Initialize API objects
auth_api = AuthAPI("https://partner-qa1.gripinvest.in")
user_api = UserAPI("https://partner-qa1.gripinvest.in")

# Login user
login_response = auth_api.login("user@example.com", "password123")
token = login_response["token"]

# Get user profile
profile = auth_api.get_user_profile(token)
print(f"User: {profile['name']}, Email: {profile['email']}")

# Update profile
update_data = {"name": "Updated Name", "phone": "+1234567890"}
updated_profile = user_api.update_user_profile(profile["id"], update_data, token)

# Logout
auth_api.logout(token)
```

### 2. User Registration Workflow

```python
# Register new user
user_data = {
    "email": "newuser@example.com",
    "password": "SecurePassword123!",
    "name": "New User",
    "phone": "+1234567890"
}

registration = user_api.register_user(user_data)
user_id = registration["user"]["id"]
token = registration["token"]

# Verify registration
assert registration["user"]["email"] == user_data["email"]
assert "token" in registration

# Login with new credentials
login_response = auth_api.login(user_data["email"], user_data["password"])
assert login_response["user"]["id"] == user_id
```

### 3. Error Handling

```python
# Test invalid credentials
try:
    auth_api.login("invalid@example.com", "wrongpassword")
except AssertionError:
    print("Invalid credentials properly rejected")

# Test validation errors
try:
    user_api.register_user({"email": "invalid-email"})
except AssertionError:
    print("Validation errors properly handled")
```

### 4. Integrated UI + API Testing

```python
from src.main.pages.login_page import LoginPage

# UI Login
login_page = LoginPage(page)
login_page.navigate_to_login("https://partner-qa1.gripinvest.in")
login_page.complete_login_flow("user@example.com", "password123", "123456")

# Extract token from browser
token = page.evaluate("() => localStorage.getItem('auth_token')")

# API verification
profile = auth_api.get_user_profile(token)
assert profile["email"] == "user@example.com"
```

## Test Execution

### 1. Running API Tests

```bash
# Run all API tests
python scripts/run_tests.py --markers "api"

# Run specific API test file
python scripts/run_tests.py --pattern "test_api_features.py"

# Run API tests with Allure reporting
python scripts/run_tests.py --markers "api" --allure-report

# Run API tests in parallel
python scripts/run_tests.py --markers "api" --parallel
```

### 2. Running Integrated Tests

```bash
# Run integrated UI+API tests
python scripts/run_tests.py --markers "integrated"

# Run performance comparison tests
python scripts/run_tests.py --markers "performance"

# Run specific test scenarios
python scripts/run_tests.py --pattern "test_integrated_features.py"
```

### 3. Test Markers

The framework uses pytest markers for test organization:

- `@pytest.mark.api`: Pure API tests
- `@pytest.mark.ui`: Pure UI tests
- `@pytest.mark.integrated`: Integrated UI+API tests
- `@pytest.mark.smoke`: Smoke test scenarios
- `@pytest.mark.performance`: Performance testing scenarios

### 4. Parallel Execution

```bash
# Run tests in parallel with auto-detection
python scripts/run_tests.py --parallel

# Run with specific number of workers
pytest src/test/features/ -n 4 --alluredir=reports/allure-results
```

## Reporting

### 1. Allure Reports

The framework integrates with Allure for comprehensive reporting:

```bash
# Generate Allure report
allure generate reports/allure-results --clean -o reports/allure-report

# Open Allure report
allure open reports/allure-report
```

### 2. Report Features

- **API Call Details**: Request/response information for each API call
- **Performance Metrics**: Response times and performance comparisons
- **Error Analysis**: Detailed error information with stack traces
- **Test Trends**: Historical test execution data
- **Environment Information**: Configuration details for each test run

### 3. Custom Reporting

```python
# Add custom information to Allure reports
import allure

@allure.step("Custom API operation")
def custom_api_operation():
    with allure.step("Making API request"):
        # API call here
        pass
    
    with allure.step("Validating response"):
        # Validation here
        pass
```

## Best Practices

### 1. Test Organization

- **Separate Concerns**: Keep API and UI tests separate when possible
- **Use Page Objects**: Encapsulate API endpoints in page objects
- **Meaningful Names**: Use descriptive test method names
- **Proper Markers**: Use appropriate pytest markers for test categorization

### 2. Error Handling

- **Validate Responses**: Always validate API response structure
- **Handle Exceptions**: Use try-catch blocks for expected errors
- **Logging**: Implement comprehensive logging for debugging
- **Retry Logic**: Use built-in retry mechanisms for flaky operations

### 3. Performance Testing

- **Baseline Measurements**: Establish performance baselines
- **Load Testing**: Test API performance under load
- **Comparison Testing**: Compare UI vs API performance
- **Monitoring**: Monitor response times and resource usage

### 4. Security Testing

- **Authentication**: Test authentication mechanisms thoroughly
- **Authorization**: Verify proper access control
- **Input Validation**: Test input validation and sanitization
- **Error Information**: Ensure error messages don't leak sensitive data

### 5. Data Management

- **Test Data**: Use dedicated test data for API testing
- **Cleanup**: Clean up test data after tests
- **Isolation**: Ensure tests don't interfere with each other
- **Environment Separation**: Use different environments for different test types

## Troubleshooting

### 1. Common Issues

**Connection Timeouts**
```python
# Increase timeout for slow environments
auth_api = AuthAPI("https://api.example.com")
auth_api.timeout = 60  # 60 seconds
```

**Authentication Issues**
```python
# Clear and reset authentication
auth_api.clear_auth_token()
auth_api.set_auth_token(new_token)
```

**Response Validation Errors**
```python
# Debug response structure
response = auth_api.login(email, password)
print(f"Response keys: {response.keys()}")
print(f"Response structure: {json.dumps(response, indent=2)}")
```

### 2. Debug Mode

Enable debug logging:

```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

### 3. Configuration Issues

Validate configuration:

```python
from src.main.config.api_config import APIConfig

config = APIConfig()
if not config.validate_configuration():
    print("Configuration validation failed")
    print(config.get_configuration_summary())
```

### 4. Performance Issues

Monitor performance:

```python
import time

start_time = time.time()
response = auth_api.login(email, password)
end_time = time.time()

print(f"Login took {end_time - start_time:.2f} seconds")
```

## Conclusion

The Partner Portal API Testing Framework provides a comprehensive solution for testing REST APIs with integrated UI testing capabilities. By following the patterns and best practices outlined in this documentation, you can create robust, maintainable, and scalable API tests that provide valuable insights into your application's behavior and performance.

For additional support or questions, refer to the project's issue tracker or contact the QA automation team. 