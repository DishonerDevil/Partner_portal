"""
Authentication API Page Object

This module provides API methods for authentication-related operations including:
- User login and logout
- User registration and profile management
- Password reset and change
- Two-factor authentication
- Session management
- Token validation

Author: QA Automation Team
Date: 2024
"""

from .base_api import BaseAPI
import allure
from typing import Dict, Optional, Any
import logging

logger = logging.getLogger(__name__)


class AuthAPI(BaseAPI):
    """
    Authentication API page object for testing login, logout, and user management.
    
    This class provides methods for all authentication-related API operations
    with proper error handling, validation, and Allure reporting integration.
    
    Features:
    - Complete login/logout flow management
    - User profile operations (get, update)
    - Password management (change, reset, forgot)
    - Two-factor authentication support
    - Session token validation and refresh
    - Comprehensive response validation
    - Allure reporting integration for test documentation
    
    Example Usage:
        auth_api = AuthAPI("https://partner-qa1.gripinvest.in")
        
        # Login user
        login_response = auth_api.login("user@example.com", "password123")
        token = login_response["token"]
        
        # Get user profile
        profile = auth_api.get_user_profile(token)
        
        # Logout user
        auth_api.logout(token)
    """
    
    def __init__(self, base_url: str, headers: Optional[Dict[str, str]] = None):
        """
        Initialize AuthAPI with base URL and optional headers.
        
        Sets up the authentication API client with the specified base URL and
        optional custom headers. Initializes the auth endpoint path and logs
        the initialization for debugging purposes.
        
        Args:
            base_url (str): Base URL for the authentication API (e.g., 'https://partner-qa1.gripinvest.in')
            headers (Dict[str, str], optional): Additional headers for requests (e.g., API keys, custom auth)
            
        Example:
            auth_api = AuthAPI("https://api.example.com")
            auth_api_with_headers = AuthAPI("https://api.example.com", {"X-API-Key": "your-key"})
        """
        super().__init__(base_url, headers)
        self.auth_endpoint = "/api/auth"
        logger.info(f"Initialized AuthAPI for {base_url}")
    
    # ==================== LOGIN OPERATIONS ====================
    
    @allure.step("Login user with email: {email}")
    def login(self, email: str, password: str, expected_status: int = 200) -> Dict[str, Any]:
        """
        Authenticate user with email and password.
        
        Performs user login by sending credentials to the authentication endpoint.
        Handles both successful and failed login scenarios with proper validation.
        Automatically sets the authentication token for subsequent requests if login is successful.
        
        The method validates the response structure and ensures required fields
        (token, user info) are present in successful login responses.
        
        Args:
            email (str): User's email address (must be valid email format)
            password (str): User's password (plain text, will be sent securely)
            expected_status (int): Expected HTTP status code (default: 200 for success)
            
        Returns:
            Dict[str, Any]: Login response containing:
                - token: Authentication token for subsequent requests
                - user: User information object with id, email, name, etc.
                - Any additional fields returned by the API
                
        Raises:
            requests.RequestException: If the API request fails (network issues, server errors)
            AssertionError: If response validation fails (missing required fields)
            
        Example:
            # Successful login
            response = auth_api.login("user@example.com", "password123")
            token = response["token"]
            user_id = response["user"]["id"]
            
            # Failed login (will raise exception)
            try:
                auth_api.login("invalid@email.com", "wrongpass", expected_status=401)
            except AssertionError:
                print("Login failed as expected")
        """
        endpoint = f"{self.auth_endpoint}/login"
        payload = {
            "email": email,
            "password": password
        }
        
        logger.info(f"Attempting login for user: {email}")
        
        response = self.post(endpoint, json_data=payload, expected_status=expected_status)
        response_data = self.get_response_json(response)
        
        # Validate successful login response
        if expected_status == 200:
            self._validate_login_response(response_data)
            
            # Set auth token for subsequent requests
            if "token" in response_data:
                self.set_auth_token(response_data["token"])
                logger.info(f"Login successful for user: {email}")
            else:
                logger.warning("Login response missing token")
        
        return response_data
    
    @allure.step("Login with invalid credentials: {email}")
    def login_with_invalid_credentials(self, email: str, password: str) -> Dict[str, Any]:
        """
        Test login with invalid credentials (negative test case).
        
        This method is specifically designed for negative testing scenarios where
        you want to verify that the API properly rejects invalid credentials.
        It automatically sets the expected status to 401 (Unauthorized).
        
        Args:
            email (str): Invalid email address (e.g., "nonexistent@example.com")
            password (str): Invalid password (e.g., "wrongpassword")
            
        Returns:
            Dict[str, Any]: Error response from the API containing error details
            
        Example:
            # Test invalid login
            error_response = auth_api.login_with_invalid_credentials("bad@email.com", "wrongpass")
            assert "error" in error_response
            assert error_response["statusCode"] == 401
        """
        return self.login(email, password, expected_status=401)
    
    @allure.step("Login with empty credentials")
    def login_with_empty_credentials(self) -> Dict[str, Any]:
        """
        Test login with empty credentials (validation test case).
        
        This method tests the API's input validation by sending empty email and
        password fields. It's useful for verifying that the API properly validates
        required fields and returns appropriate validation error messages.
        
        Returns:
            Dict[str, Any]: Validation error response from the API
            
        Example:
            # Test empty credentials validation
            validation_error = auth_api.login_with_empty_credentials()
            assert validation_error["statusCode"] == 400
            assert "email" in validation_error["errors"]
            assert "password" in validation_error["errors"]
        """
        endpoint = f"{self.auth_endpoint}/login"
        payload = {
            "email": "",
            "password": ""
        }
        
        logger.info("Attempting login with empty credentials")
        
        response = self.post(endpoint, json_data=payload, expected_status=400)
        return self.get_response_json(response)
    
    # ==================== LOGOUT OPERATIONS ====================
    
    @allure.step("Logout user")
    def logout(self, token: Optional[str] = None, expected_status: int = 200) -> Dict[str, Any]:
        """
        Logout user and invalidate session token.
        
        Performs user logout by sending a request to invalidate the current
        session token. After successful logout, the token becomes invalid
        and cannot be used for subsequent authenticated requests.
        
        The method automatically clears the stored authentication token
        from the session headers after logout.
        
        Args:
            token (str, optional): Authentication token to logout (uses session token if not provided)
            expected_status (int): Expected HTTP status code (default: 200 for success)
            
        Returns:
            Dict[str, Any]: Logout response from the API (usually success message)
            
        Example:
            # Logout with current session token
            logout_response = auth_api.logout()
            
            # Logout with specific token
            logout_response = auth_api.logout("specific-token")
            
            # Verify logout was successful
            assert logout_response["message"] == "Logged out successfully"
        """
        endpoint = f"{self.auth_endpoint}/logout"
        
        # Use provided token or session token
        if token:
            self.set_auth_token(token)
        
        logger.info("Attempting user logout")
        
        response = self.post(endpoint, expected_status=expected_status)
        response_data = self.get_response_json(response)
        
        # Clear auth token after logout
        self.clear_auth_token()
        logger.info("User logout successful")
        
        return response_data
    
    # ==================== USER PROFILE OPERATIONS ====================
    
    @allure.step("Get user profile")
    def get_user_profile(self, token: Optional[str] = None, expected_status: int = 200) -> Dict[str, Any]:
        """
        Retrieve current user's profile information.
        
        Fetches the authenticated user's profile data including personal
        information, preferences, and account details. The method validates
        the response structure to ensure required fields are present.
        
        Args:
            token (str, optional): Authentication token (uses session token if not provided)
            expected_status (int): Expected HTTP status code (default: 200 for success)
            
        Returns:
            Dict[str, Any]: User profile data containing:
                - id: Unique user identifier
                - email: User's email address
                - name: User's full name
                - phone: User's phone number (if available)
                - Any additional profile fields returned by the API
                
        Example:
            # Get profile using current session
            profile = auth_api.get_user_profile()
            print(f"User: {profile['name']} ({profile['email']})")
            
            # Get profile with specific token
            profile = auth_api.get_user_profile("token-here")
            user_id = profile["id"]
        """
        endpoint = f"{self.auth_endpoint}/profile"
        
        # Use provided token or session token
        if token:
            self.set_auth_token(token)
        
        logger.info("Retrieving user profile")
        
        response = self.get(endpoint, expected_status=expected_status)
        response_data = self.get_response_json(response)
        
        # Validate profile response
        if expected_status == 200:
            self._validate_profile_response(response_data)
        
        return response_data
    
    @allure.step("Update user profile")
    def update_user_profile(self, profile_data: Dict[str, Any], token: Optional[str] = None, 
                           expected_status: int = 200) -> Dict[str, Any]:
        """
        Update user profile information.
        
        Updates the authenticated user's profile with the provided data.
        Only the fields included in profile_data will be updated;
        other fields remain unchanged.
        
        Args:
            profile_data (Dict[str, Any]): Profile data to update containing:
                - name: User's full name (optional)
                - phone: User's phone number (optional)
                - company: User's company name (optional)
                - Any other updatable profile fields
            token (str, optional): Authentication token (uses session token if not provided)
            expected_status (int): Expected HTTP status code (default: 200 for success)
            
        Returns:
            Dict[str, Any]: Updated profile data (complete profile after update)
            
        Example:
            # Update user name and phone
            update_data = {
                "name": "John Doe",
                "phone": "+1234567890"
            }
            updated_profile = auth_api.update_user_profile(update_data)
            
            # Verify update was successful
            assert updated_profile["name"] == "John Doe"
            assert updated_profile["phone"] == "+1234567890"
        """
        endpoint = f"{self.auth_endpoint}/profile"
        
        # Use provided token or session token
        if token:
            self.set_auth_token(token)
        
        logger.info(f"Updating user profile with data: {profile_data}")
        
        response = self.put(endpoint, json_data=profile_data, expected_status=expected_status)
        response_data = self.get_response_json(response)
        
        return response_data
    
    # ==================== PASSWORD OPERATIONS ====================
    
    @allure.step("Change user password")
    def change_password(self, current_password: str, new_password: str, token: Optional[str] = None,
                       expected_status: int = 200) -> Dict[str, Any]:
        """
        Change user password.
        
        Changes the authenticated user's password by providing the current
        password and the new desired password. The API validates the current
        password before allowing the change.
        
        Args:
            current_password (str): User's current password (for verification)
            new_password (str): New password to set (must meet security requirements)
            token (str, optional): Authentication token (uses session token if not provided)
            expected_status (int): Expected HTTP status code (default: 200 for success)
            
        Returns:
            Dict[str, Any]: Password change response (usually success message)
            
        Example:
            # Change password
            response = auth_api.change_password("oldpass123", "newpass456")
            assert response["message"] == "Password changed successfully"
            
            # Test with wrong current password
            try:
                auth_api.change_password("wrongpass", "newpass456", expected_status=400)
            except AssertionError:
                print("Password change failed as expected")
        """
        endpoint = f"{self.auth_endpoint}/change-password"
        payload = {
            "currentPassword": current_password,
            "newPassword": new_password
        }
        
        # Use provided token or session token
        if token:
            self.set_auth_token(token)
        
        logger.info("Attempting password change")
        
        response = self.post(endpoint, json_data=payload, expected_status=expected_status)
        response_data = self.get_response_json(response)
        
        return response_data
    
    @allure.step("Request password reset for email: {email}")
    def request_password_reset(self, email: str, expected_status: int = 200) -> Dict[str, Any]:
        """
        Request password reset for user account.
        
        Initiates the password reset process by sending a reset link or code
        to the user's email address. This is typically used when a user
        forgets their password and needs to reset it.
        
        Args:
            email (str): User's email address (must be registered in the system)
            expected_status (int): Expected HTTP status code (default: 200 for success)
            
        Returns:
            Dict[str, Any]: Password reset request response (usually success message)
            
        Example:
            # Request password reset
            response = auth_api.request_password_reset("user@example.com")
            assert response["message"] == "Password reset email sent"
            
            # Test with non-existent email
            try:
                auth_api.request_password_reset("nonexistent@example.com", expected_status=404)
            except AssertionError:
                print("Password reset request failed as expected")
        """
        endpoint = f"{self.auth_endpoint}/forgot-password"
        payload = {"email": email}
        
        logger.info(f"Requesting password reset for email: {email}")
        
        response = self.post(endpoint, json_data=payload, expected_status=expected_status)
        response_data = self.get_response_json(response)
        
        return response_data
    
    @allure.step("Reset password with token")
    def reset_password(self, reset_token: str, new_password: str, expected_status: int = 200) -> Dict[str, Any]:
        """
        Reset password using reset token.
        
        Completes the password reset process using a token received via email
        or SMS. This method is called after requesting a password reset and
        receiving the reset token.
        
        Args:
            reset_token (str): Password reset token (received via email/SMS)
            new_password (str): New password to set (must meet security requirements)
            expected_status (int): Expected HTTP status code (default: 200 for success)
            
        Returns:
            Dict[str, Any]: Password reset response (usually success message)
            
        Example:
            # Reset password with token
            response = auth_api.reset_password("reset-token-123", "newpassword456")
            assert response["message"] == "Password reset successfully"
            
            # Test with invalid token
            try:
                auth_api.reset_password("invalid-token", "newpass", expected_status=400)
            except AssertionError:
                print("Password reset failed as expected")
        """
        endpoint = f"{self.auth_endpoint}/reset-password"
        payload = {
            "token": reset_token,
            "newPassword": new_password
        }
        
        logger.info("Attempting password reset with token")
        
        response = self.post(endpoint, json_data=payload, expected_status=expected_status)
        response_data = self.get_response_json(response)
        
        return response_data
    
    # ==================== TWO-FACTOR AUTHENTICATION ====================
    
    @allure.step("Send two-factor authentication code")
    def send_2fa_code(self, email: str, expected_status: int = 200) -> Dict[str, Any]:
        """
        Send two-factor authentication code to user.
        
        Initiates the 2FA process by sending a verification code to the user's
        email address. This is typically used as an additional security layer
        after successful login with username/password.
        
        Args:
            email (str): User's email address (must be registered and 2FA enabled)
            expected_status (int): Expected HTTP status code (default: 200 for success)
            
        Returns:
            Dict[str, Any]: 2FA code sending response (usually success message)
            
        Example:
            # Send 2FA code
            response = auth_api.send_2fa_code("user@example.com")
            assert response["message"] == "2FA code sent to email"
        """
        endpoint = f"{self.auth_endpoint}/send-2fa"
        payload = {"email": email}
        
        logger.info(f"Sending 2FA code to email: {email}")
        
        response = self.post(endpoint, json_data=payload, expected_status=expected_status)
        response_data = self.get_response_json(response)
        
        return response_data
    
    @allure.step("Verify two-factor authentication code")
    def verify_2fa_code(self, email: str, code: str, expected_status: int = 200) -> Dict[str, Any]:
        """
        Verify two-factor authentication code.
        
        Verifies the 2FA code sent to the user's email. This completes the
        two-factor authentication process and typically returns a final
        authentication token.
        
        Args:
            email (str): User's email address (must match the one used in send_2fa_code)
            code (str): 2FA verification code (received via email)
            expected_status (int): Expected HTTP status code (default: 200 for success)
            
        Returns:
            Dict[str, Any]: 2FA verification response containing:
                - token: Final authentication token (if verification successful)
                - user: User information
                - Any additional fields returned by the API
                
        Example:
            # Verify 2FA code
            response = auth_api.verify_2fa_code("user@example.com", "123456")
            token = response["token"]
            user_id = response["user"]["id"]
        """
        endpoint = f"{self.auth_endpoint}/verify-2fa"
        payload = {
            "email": email,
            "code": code
        }
        
        logger.info(f"Verifying 2FA code for email: {email}")
        
        response = self.post(endpoint, json_data=payload, expected_status=expected_status)
        response_data = self.get_response_json(response)
        
        return response_data
    
    # ==================== SESSION OPERATIONS ====================
    
    @allure.step("Validate session token")
    def validate_session(self, token: Optional[str] = None, expected_status: int = 200) -> Dict[str, Any]:
        """
        Validate current session token.
        
        Checks if the current authentication token is still valid and not expired.
        This is useful for verifying token status before making authenticated requests
        or for implementing token refresh logic.
        
        Args:
            token (str, optional): Authentication token to validate (uses session token if not provided)
            expected_status (int): Expected HTTP status code (default: 200 for valid token)
            
        Returns:
            Dict[str, Any]: Session validation response containing:
                - valid: Boolean indicating if token is valid
                - expiresAt: Token expiration timestamp (if available)
                - Any additional validation details
                
        Example:
            # Validate current session
            validation = auth_api.validate_session()
            if validation["valid"]:
                print("Session is still valid")
            else:
                print("Session expired, need to refresh")
                
            # Validate specific token
            validation = auth_api.validate_session("specific-token")
        """
        endpoint = f"{self.auth_endpoint}/validate-session"
        
        # Use provided token or session token
        if token:
            self.set_auth_token(token)
        
        logger.info("Validating session token")
        
        response = self.get(endpoint, expected_status=expected_status)
        response_data = self.get_response_json(response)
        
        return response_data
    
    @allure.step("Refresh session token")
    def refresh_session(self, refresh_token: str, expected_status: int = 200) -> Dict[str, Any]:
        """
        Refresh authentication token using refresh token.
        
        Obtains a new authentication token using a refresh token. This is
        typically used when the current access token is about to expire or
        has already expired. The method automatically updates the session
        with the new token if refresh is successful.
        
        Args:
            refresh_token (str): Refresh token (obtained during login or previous refresh)
            expected_status (int): Expected HTTP status code (default: 200 for success)
            
        Returns:
            Dict[str, Any]: Token refresh response containing:
                - token: New authentication token
                - refreshToken: New refresh token (if provided)
                - expiresAt: New token expiration timestamp (if available)
                
        Example:
            # Refresh session token
            response = auth_api.refresh_session("refresh-token-123")
            new_token = response["token"]
            
            # Verify new token is set in session
            assert auth_api.session.headers["Authorization"] == f"Bearer {new_token}"
        """
        endpoint = f"{self.auth_endpoint}/refresh"
        payload = {"refreshToken": refresh_token}
        
        logger.info("Refreshing session token")
        
        response = self.post(endpoint, json_data=payload, expected_status=expected_status)
        response_data = self.get_response_json(response)
        
        # Update session token if refresh successful
        if expected_status == 200 and "token" in response_data:
            self.set_auth_token(response_data["token"])
        
        return response_data
    
    # ==================== VALIDATION METHODS ====================
    
    def _validate_login_response(self, response_data: Dict[str, Any]) -> None:
        """
        Validate login response structure and required fields.
        
        Internal method that validates the structure of login response data.
        Ensures that all required fields (token, user object with id and email)
        are present in the response. Raises AssertionError if validation fails.
        
        This method is called automatically by the login() method for successful
        login responses (status 200).
        
        Args:
            response_data (Dict[str, Any]): Login response data to validate
            
        Raises:
            AssertionError: If required fields are missing from the response
            
        Example:
            # This method is called internally, but you can test it directly:
            try:
                auth_api._validate_login_response({"token": "abc", "user": {"id": "123", "email": "test@example.com"}})
                print("Validation passed")
            except AssertionError as e:
                print(f"Validation failed: {e}")
        """
        required_keys = ["token", "user"]
        # Check if all required keys exist in response_data
        for key in required_keys:
            if key not in response_data:
                raise AssertionError(f"Required key '{key}' not found in response")
        
        # Validate user object
        user = response_data["user"]
        user_required_keys = ["id", "email"]
        for key in user_required_keys:
            if key not in user:
                raise AssertionError(f"Required user key '{key}' not found in response")
        
        logger.info("Login response validation passed")
    
    def _validate_profile_response(self, response_data: Dict[str, Any]) -> None:
        """
        Validate user profile response structure.
        
        Internal method that validates the structure of profile response data.
        Ensures that required fields (id, email) are present in the response.
        Raises AssertionError if validation fails.
        
        This method is called automatically by the get_user_profile() method
        for successful profile responses (status 200).
        
        Args:
            response_data (Dict[str, Any]): Profile response data to validate
            
        Raises:
            AssertionError: If required fields are missing from the response
            
        Example:
            # This method is called internally, but you can test it directly:
            try:
                auth_api._validate_profile_response({"id": "123", "email": "test@example.com"})
                print("Profile validation passed")
            except AssertionError as e:
                print(f"Profile validation failed: {e}")
        """
        required_keys = ["id", "email"]
        for key in required_keys:
            if key not in response_data:
                raise AssertionError(f"Required key '{key}' not found in response")
        
        logger.info("Profile response validation passed")
    
    # ==================== UTILITY METHODS ====================
    
    def get_auth_token_from_response(self, login_response: Dict[str, Any]) -> str:
        """
        Extract authentication token from login response.
        
        Utility method to safely extract the authentication token from a
        login response. This is useful when you need to store or pass the
        token separately from the full response.
        
        Args:
            login_response (Dict[str, Any]): Login response data containing the token
            
        Returns:
            str: Authentication token
            
        Raises:
            KeyError: If token is not found in the response
            
        Example:
            # Extract token from login response
            login_response = auth_api.login("user@example.com", "password123")
            token = auth_api.get_auth_token_from_response(login_response)
            
            # Use token for other API calls
            other_api.set_auth_token(token)
        """
        if "token" not in login_response:
            raise KeyError("Token not found in login response")
        
        return login_response["token"]
    
    def get_user_id_from_response(self, response: Dict[str, Any]) -> str:
        """
        Extract user ID from response.
        
        Utility method to safely extract the user ID from various types of
        API responses. Handles different response structures where user ID
        might be at the top level or nested within a user object.
        
        Args:
            response (Dict[str, Any]): Response data containing user info
            
        Returns:
            str: User ID
            
        Raises:
            KeyError: If user ID is not found in the response
            
        Example:
            # Extract user ID from login response
            login_response = auth_api.login("user@example.com", "password123")
            user_id = auth_api.get_user_id_from_response(login_response)
            
            # Extract user ID from profile response
            profile_response = auth_api.get_user_profile()
            user_id = auth_api.get_user_id_from_response(profile_response)
        """
        if "user" in response and "id" in response["user"]:
            return response["user"]["id"]
        elif "id" in response:
            return response["id"]
        else:
            raise KeyError("User ID not found in response") 