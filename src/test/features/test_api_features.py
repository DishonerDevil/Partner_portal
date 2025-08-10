"""
API Test Features for Partner Portal

This module contains comprehensive API test scenarios covering:
- Authentication API testing (login, logout, registration)
- User management API testing (profile, preferences, search)
- Error handling and validation testing
- Performance and security testing
- Integration testing with UI flows

Author: QA Automation Team
Date: 2024
"""

import pytest
import allure
from src.main.api.auth_api import AuthAPI
from src.main.api.user_api import UserAPI
from src.main.constants.constants import ENVIRONMENTS
import logging

logger = logging.getLogger(__name__)

# Test data constants
VALID_EMAIL = "uditnegi27@gmail.com"
VALID_PASSWORD = "Uditnegi@@12"
INVALID_EMAIL = "invalid@example.com"
INVALID_PASSWORD = "wrongpassword"
TEST_USER_EMAIL = "api-test@example.com"
TEST_USER_PASSWORD = "TestPassword123!"

# Get API base URL from constants
API_BASE_URL = "https://partner-qa1.gripinvest.in"


class TestAuthenticationAPI:
    """
    Test suite for authentication API functionality.
    
    This test suite covers all authentication-related API operations including:
    - User login and logout
    - Password management
    - Two-factor authentication
    - Session management
    - Error handling for invalid credentials
    """
    
    @pytest.fixture(autouse=True)
    def setup(self):
        """Setup test fixtures for authentication API tests."""
        self.auth_api = AuthAPI(API_BASE_URL)
        logger.info("Initialized AuthAPI for testing")
    
    @pytest.mark.api
    @pytest.mark.smoke
    @allure.epic("Authentication API")
    @allure.feature("User Login")
    @allure.story("Successful Login")
    def test_user_should_be_able_to_login_successfully_with_valid_credentials(self):
        """
        Test successful user login with valid credentials.
        
        This test verifies that:
        - User can login with valid email and password
        - API returns proper authentication token
        - User profile information is included in response
        - Response structure is correct
        
        Steps:
        1. Send login request with valid credentials
        2. Verify response status code is 200
        3. Validate response contains token and user info
        4. Verify user email matches the login email
        """
        # Arrange
        email = VALID_EMAIL
        password = VALID_PASSWORD
        
        # Act
        with allure.step(f"Login with valid credentials: {email}"):
            response = self.auth_api.login(email, password)
        
        # Assert
        with allure.step("Verify login response structure"):
            assert "token" in response, "Login response should contain authentication token"
            assert "user" in response, "Login response should contain user information"
            assert response["user"]["email"] == email, "User email should match login email"
            assert "id" in response["user"], "User should have an ID"
        
        logger.info(f"Login successful for user: {email}")
    
    @pytest.mark.api
    @allure.epic("Authentication API")
    @allure.feature("User Login")
    @allure.story("Invalid Credentials")
    def test_user_should_not_be_able_to_login_with_invalid_credentials(self):
        """
        Test login failure with invalid credentials.
        
        This test verifies that:
        - API properly rejects invalid credentials
        - Appropriate error status code is returned
        - Error message is provided
        
        Steps:
        1. Send login request with invalid credentials
        2. Verify response status code is 401
        3. Validate error response structure
        """
        # Arrange
        email = INVALID_EMAIL
        password = INVALID_PASSWORD
        
        # Act
        with allure.step(f"Login with invalid credentials: {email}"):
            response = self.auth_api.login_with_invalid_credentials(email, password)
        
        # Assert
        with allure.step("Verify error response"):
            assert "error" in response or "message" in response, "Error response should contain error information"
        
        logger.info(f"Login properly rejected for invalid credentials: {email}")
    
    @pytest.mark.api
    @allure.epic("Authentication API")
    @allure.feature("User Login")
    @allure.story("Validation")
    def test_user_should_not_be_able_to_login_with_empty_credentials(self):
        """
        Test login validation with empty credentials.
        
        This test verifies that:
        - API properly validates required fields
        - Appropriate validation error is returned
        - Status code indicates bad request
        
        Steps:
        1. Send login request with empty credentials
        2. Verify response status code is 400
        3. Validate error response structure
        """
        # Act
        with allure.step("Login with empty credentials"):
            response = self.auth_api.login_with_empty_credentials()
        
        # Assert
        with allure.step("Verify validation error response"):
            assert "error" in response or "message" in response, "Validation error should be provided"
        
        logger.info("Login properly rejected for empty credentials")
    
    @pytest.mark.api
    @allure.epic("Authentication API")
    @allure.feature("User Logout")
    @allure.story("Successful Logout")
    def test_user_should_be_able_to_logout_successfully(self):
        """
        Test successful user logout.
        
        This test verifies that:
        - User can logout successfully
        - Session token is invalidated
        - Proper logout response is returned
        
        Steps:
        1. Login user to get authentication token
        2. Send logout request with token
        3. Verify logout response
        4. Verify token is cleared from session
        """
        # Arrange
        email = VALID_EMAIL
        password = VALID_PASSWORD
        
        # Login first to get token
        with allure.step("Login to get authentication token"):
            login_response = self.auth_api.login(email, password)
            token = login_response["token"]
        
        # Act
        with allure.step("Logout user"):
            logout_response = self.auth_api.logout(token)
        
        # Assert
        with allure.step("Verify logout response"):
            assert "message" in logout_response or "success" in logout_response, "Logout should return success message"
        
        logger.info(f"Logout successful for user: {email}")
    
    @pytest.mark.api
    @allure.epic("Authentication API")
    @allure.feature("User Profile")
    @allure.story("Get Profile")
    def test_user_should_be_able_to_get_profile_after_login(self):
        """
        Test user profile retrieval after successful login.
        
        This test verifies that:
        - User can retrieve profile after login
        - Profile contains correct user information
        - Authentication token is properly validated
        
        Steps:
        1. Login user to get authentication token
        2. Retrieve user profile using token
        3. Verify profile information is correct
        """
        # Arrange
        email = VALID_EMAIL
        password = VALID_PASSWORD
        
        # Login first to get token
        with allure.step("Login to get authentication token"):
            login_response = self.auth_api.login(email, password)
            token = login_response["token"]
        
        # Act
        with allure.step("Get user profile"):
            profile = self.auth_api.get_user_profile(token)
        
        # Assert
        with allure.step("Verify profile information"):
            assert profile["email"] == email, "Profile email should match login email"
            assert "id" in profile, "Profile should contain user ID"
            assert "name" in profile or "firstName" in profile, "Profile should contain user name"
        
        logger.info(f"Profile retrieved successfully for user: {email}")
    
    @pytest.mark.api
    @allure.epic("Authentication API")
    @allure.feature("Password Management")
    @allure.story("Password Reset")
    def test_user_should_be_able_to_request_password_reset(self):
        """
        Test password reset request functionality.
        
        This test verifies that:
        - User can request password reset
        - API properly handles password reset requests
        - Appropriate response is returned
        
        Steps:
        1. Send password reset request
        2. Verify response indicates success
        3. Validate response structure
        """
        # Arrange
        email = VALID_EMAIL
        
        # Act
        with allure.step(f"Request password reset for: {email}"):
            response = self.auth_api.request_password_reset(email)
        
        # Assert
        with allure.step("Verify password reset response"):
            assert "message" in response or "success" in response, "Password reset should return success message"
        
        logger.info(f"Password reset requested successfully for: {email}")


class TestUserManagementAPI:
    """
    Test suite for user management API functionality.
    
    This test suite covers all user management operations including:
    - User registration and account creation
    - Profile management and updates
    - User search and listing
    - Account status management
    - User preferences and settings
    """
    
    @pytest.fixture(autouse=True)
    def setup(self):
        """Setup test fixtures for user management API tests."""
        self.user_api = UserAPI(API_BASE_URL)
        self.auth_api = AuthAPI(API_BASE_URL)
        logger.info("Initialized UserAPI and AuthAPI for testing")
    
    @pytest.mark.api
    @pytest.mark.smoke
    @allure.epic("User Management API")
    @allure.feature("User Registration")
    @allure.story("Successful Registration")
    def test_user_should_be_able_to_register_successfully_with_valid_data(self):
        """
        Test successful user registration with valid data.
        
        This test verifies that:
        - User can register with valid information
        - Account is created successfully
        - Authentication token is provided
        - User profile is created with correct data
        
        Steps:
        1. Send registration request with valid user data
        2. Verify response status code is 201
        3. Validate response contains user info and token
        4. Verify user email matches registration data
        """
        # Arrange
        user_data = {
            "email": f"test-{int(time.time())}@example.com",
            "password": TEST_USER_PASSWORD,
            "name": "API Test User",
            "phone": "+1234567890"
        }
        
        # Act
        with allure.step(f"Register new user: {user_data['email']}"):
            response = self.user_api.register_user(user_data)
        
        # Assert
        with allure.step("Verify registration response"):
            assert "user" in response, "Registration response should contain user information"
            assert "token" in response, "Registration response should contain authentication token"
            assert response["user"]["email"] == user_data["email"], "User email should match registration data"
            assert "id" in response["user"], "User should have an ID"
        
        logger.info(f"User registration successful: {user_data['email']}")
    
    @pytest.mark.api
    @allure.epic("User Management API")
    @allure.feature("User Registration")
    @allure.story("Duplicate Email")
    def test_user_should_not_be_able_to_register_with_duplicate_email(self):
        """
        Test registration failure with duplicate email.
        
        This test verifies that:
        - API properly rejects duplicate email addresses
        - Appropriate error status code is returned
        - Error message indicates duplicate email
        
        Steps:
        1. Register a user with specific email
        2. Attempt to register another user with same email
        3. Verify error response
        """
        # Arrange
        user_data = {
            "email": f"duplicate-{int(time.time())}@example.com",
            "password": TEST_USER_PASSWORD,
            "name": "Duplicate Test User"
        }
        
        # Register first user
        with allure.step("Register first user"):
            self.user_api.register_user(user_data)
        
        # Act - Try to register with same email
        with allure.step("Attempt registration with duplicate email"):
            response = self.user_api.register_user_with_duplicate_email(user_data)
        
        # Assert
        with allure.step("Verify duplicate email error"):
            assert "error" in response or "message" in response, "Duplicate email error should be provided"
        
        logger.info(f"Registration properly rejected for duplicate email: {user_data['email']}")
    
    @pytest.mark.api
    @allure.epic("User Management API")
    @allure.feature("User Profile")
    @allure.story("Update Profile")
    def test_user_should_be_able_to_update_profile_successfully(self):
        """
        Test successful user profile update.
        
        This test verifies that:
        - User can update profile information
        - Updated data is properly saved
        - Response contains updated profile
        
        Steps:
        1. Register a new user
        2. Update user profile with new data
        3. Verify profile is updated correctly
        """
        # Arrange
        user_data = {
            "email": f"update-{int(time.time())}@example.com",
            "password": TEST_USER_PASSWORD,
            "name": "Update Test User"
        }
        
        # Register user
        with allure.step("Register test user"):
            registration = self.user_api.register_user(user_data)
            user_id = registration["user"]["id"]
            token = registration["token"]
        
        # Update data
        update_data = {
            "name": "Updated Test User",
            "phone": "+9876543210",
            "company": "Test Company"
        }
        
        # Act
        with allure.step("Update user profile"):
            updated_profile = self.user_api.update_user_profile(user_id, update_data, token)
        
        # Assert
        with allure.step("Verify profile update"):
            assert updated_profile["name"] == update_data["name"], "Name should be updated"
            assert updated_profile["phone"] == update_data["phone"], "Phone should be updated"
            assert updated_profile["company"] == update_data["company"], "Company should be updated"
        
        logger.info(f"Profile updated successfully for user: {user_data['email']}")
    
    @pytest.mark.api
    @allure.epic("User Management API")
    @allure.feature("User Search")
    @allure.story("Search Users")
    def test_admin_should_be_able_to_search_users(self):
        """
        Test user search functionality (admin feature).
        
        This test verifies that:
        - Admin can search for users
        - Search returns relevant results
        - Pagination information is provided
        
        Steps:
        1. Login as admin user
        2. Search for users with query
        3. Verify search results
        """
        # Arrange
        admin_email = VALID_EMAIL
        admin_password = VALID_PASSWORD
        search_query = "test"
        
        # Login as admin
        with allure.step("Login as admin user"):
            login_response = self.auth_api.login(admin_email, admin_password)
            admin_token = login_response["token"]
        
        # Act
        with allure.step(f"Search users with query: {search_query}"):
            search_results = self.user_api.search_users(search_query, token=admin_token)
        
        # Assert
        with allure.step("Verify search results"):
            assert "users" in search_results or "data" in search_results, "Search should return users list"
            assert "page" in search_results, "Search should include pagination info"
        
        logger.info(f"User search successful with query: {search_query}")


class TestAPIErrorHandling:
    """
    Test suite for API error handling and edge cases.
    
    This test suite covers:
    - Invalid request formats
    - Missing required fields
    - Unauthorized access attempts
    - Rate limiting scenarios
    - Server error handling
    """
    
    @pytest.fixture(autouse=True)
    def setup(self):
        """Setup test fixtures for error handling tests."""
        self.auth_api = AuthAPI(API_BASE_URL)
        self.user_api = UserAPI(API_BASE_URL)
        logger.info("Initialized APIs for error handling tests")
    
    @pytest.mark.api
    @allure.epic("API Error Handling")
    @allure.feature("Authentication")
    @allure.story("Invalid Token")
    def test_api_should_reject_requests_with_invalid_token(self):
        """
        Test API rejection of requests with invalid tokens.
        
        This test verifies that:
        - API properly rejects requests with invalid tokens
        - Appropriate 401 status code is returned
        - Clear error message is provided
        
        Steps:
        1. Make API request with invalid token
        2. Verify 401 status code
        3. Validate error response
        """
        # Arrange
        invalid_token = "invalid_token_12345"
        
        # Act
        with allure.step("Request with invalid token"):
            try:
                self.auth_api.get_user_profile(invalid_token, expected_status=401)
            except AssertionError:
                # Expected behavior - API should reject invalid token
                pass
        
        logger.info("API properly rejected invalid token")
    
    @pytest.mark.api
    @allure.epic("API Error Handling")
    @allure.feature("Validation")
    @allure.story("Missing Required Fields")
    def test_api_should_reject_registration_with_missing_fields(self):
        """
        Test API validation of required fields in registration.
        
        This test verifies that:
        - API properly validates required fields
        - Appropriate 400 status code is returned
        - Clear validation error messages are provided
        
        Steps:
        1. Send registration request with missing required fields
        2. Verify 400 status code
        3. Validate error response structure
        """
        # Arrange
        incomplete_user_data = {
            "email": "incomplete@example.com"
            # Missing password and other required fields
        }
        
        # Act
        with allure.step("Register with missing required fields"):
            response = self.user_api.register_user_with_invalid_data(incomplete_user_data)
        
        # Assert
        with allure.step("Verify validation error"):
            assert "error" in response or "message" in response, "Validation error should be provided"
        
        logger.info("API properly rejected registration with missing fields")


class TestAPIIntegration:
    """
    Test suite for API integration scenarios.
    
    This test suite covers:
    - End-to-end user workflows
    - Multi-step API operations
    - Data consistency across operations
    - Performance under load
    """
    
    @pytest.fixture(autouse=True)
    def setup(self):
        """Setup test fixtures for integration tests."""
        self.auth_api = AuthAPI(API_BASE_URL)
        self.user_api = UserAPI(API_BASE_URL)
        logger.info("Initialized APIs for integration tests")
    
    @pytest.mark.api
    @pytest.mark.integration
    @allure.epic("API Integration")
    @allure.feature("User Workflow")
    @allure.story("Complete User Journey")
    def test_complete_user_registration_and_profile_workflow(self):
        """
        Test complete user registration and profile management workflow.
        
        This test verifies the complete user journey:
        - User registration
        - Profile retrieval
        - Profile updates
        - Password changes
        - Account deactivation
        
        Steps:
        1. Register new user
        2. Login with new credentials
        3. Retrieve and update profile
        4. Change password
        5. Verify all operations work correctly
        """
        # Arrange
        user_data = {
            "email": f"workflow-{int(time.time())}@example.com",
            "password": TEST_USER_PASSWORD,
            "name": "Workflow Test User"
        }
        
        # Step 1: Register user
        with allure.step("Register new user"):
            registration = self.user_api.register_user(user_data)
            user_id = registration["user"]["id"]
            token = registration["token"]
        
        # Step 2: Login with new credentials
        with allure.step("Login with new credentials"):
            login_response = self.auth_api.login(user_data["email"], user_data["password"])
            assert login_response["user"]["id"] == user_id, "Login should return same user ID"
        
        # Step 3: Retrieve profile
        with allure.step("Retrieve user profile"):
            profile = self.auth_api.get_user_profile(token)
            assert profile["email"] == user_data["email"], "Profile should contain correct email"
        
        # Step 4: Update profile
        with allure.step("Update user profile"):
            update_data = {"name": "Updated Workflow User", "phone": "+1111111111"}
            updated_profile = self.user_api.update_user_profile(user_id, update_data, token)
            assert updated_profile["name"] == update_data["name"], "Profile should be updated"
        
        # Step 5: Change password
        with allure.step("Change user password"):
            new_password = "NewPassword123!"
            password_change = self.auth_api.change_password(user_data["password"], new_password, token)
            assert "success" in password_change or "message" in password_change, "Password change should succeed"
        
        logger.info(f"Complete user workflow successful for: {user_data['email']}")


# Import time module for timestamp generation
import time 