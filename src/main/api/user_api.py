"""
User Management API Page Object

This module provides API methods for user management operations including:
- User registration and account creation
- User profile management and updates
- User data retrieval and search
- Account status management
- User preferences and settings
- Account deletion and deactivation

Author: QA Automation Team
Date: 2024
"""

from .base_api import BaseAPI
import allure
from typing import Dict, Optional, Any, List
import logging

logger = logging.getLogger(__name__)


class UserAPI(BaseAPI):
    """
    User Management API page object for testing user-related operations.
    
    This class provides methods for all user management API operations
    including registration, profile management, and account operations.
    
    Features:
    - Complete user registration and account creation
    - User profile management (get, update, search)
    - User listing and pagination support
    - Account status management (activate, deactivate, delete)
    - User preferences and settings management
    - Comprehensive response validation
    - Allure reporting integration for test documentation
    
    Example Usage:
        user_api = UserAPI("https://partner-qa1.gripinvest.in")
        
        # Register new user
        user_data = {"email": "test@example.com", "password": "password123"}
        registration = user_api.register_user(user_data)
        
        # Get user details
        user_details = user_api.get_user_by_id(registration["user"]["id"])
        
        # Update user profile
        update_data = {"name": "John Doe", "phone": "+1234567890"}
        updated_user = user_api.update_user_profile(registration["user"]["id"], update_data)
    """
    
    def __init__(self, base_url: str, headers: Optional[Dict[str, str]] = None):
        """
        Initialize UserAPI with base URL and optional headers.
        
        Sets up the user management API client with the specified base URL and
        optional custom headers. Initializes the user endpoint path and logs
        the initialization for debugging purposes.
        
        Args:
            base_url (str): Base URL for the user management API (e.g., 'https://partner-qa1.gripinvest.in')
            headers (Dict[str, str], optional): Additional headers for requests (e.g., API keys, custom auth)
            
        Example:
            user_api = UserAPI("https://api.example.com")
            user_api_with_headers = UserAPI("https://api.example.com", {"X-API-Key": "your-key"})
        """
        super().__init__(base_url, headers)
        self.user_endpoint = "/api/users"
        logger.info(f"Initialized UserAPI for {base_url}")
    
    # ==================== USER REGISTRATION ====================
    
    @allure.step("Register new user with email: {user_data.get('email', 'N/A')}")
    def register_user(self, user_data: Dict[str, Any], expected_status: int = 201) -> Dict[str, Any]:
        """
        Register a new user account.
        
        Creates a new user account with the provided data. This method handles
        the complete registration process including validation, duplicate email
        checks, and account creation. For successful registrations, it automatically
        sets the authentication token for subsequent requests.
        
        The method validates the response structure to ensure all required fields
        (user object with id and email, token) are present in successful responses.
        
        Args:
            user_data (Dict[str, Any]): User registration data containing:
                - email: User's email address (required, must be unique)
                - password: User's password (required, must meet security requirements)
                - name: User's full name (optional)
                - phone: User's phone number (optional)
                - company: User's company name (optional)
                - role: User's role in the system (optional)
            expected_status (int): Expected HTTP status code (default: 201 for created)
            
        Returns:
            Dict[str, Any]: Registration response containing:
                - user: User information object with id, email, name, etc.
                - token: Authentication token for the new user
                - Any additional fields returned by the API
                
        Raises:
            requests.RequestException: If the API request fails (network issues, server errors)
            AssertionError: If response validation fails (missing required fields)
            
        Example:
            # Register new user
            user_data = {
                "email": "newuser@example.com",
                "password": "password123",
                "name": "John Doe",
                "phone": "+1234567890"
            }
            registration = user_api.register_user(user_data)
            user_id = registration["user"]["id"]
            token = registration["token"]
            
            # Test duplicate email registration
            try:
                user_api.register_user(user_data, expected_status=409)
            except AssertionError:
                print("Duplicate email registration failed as expected")
        """
        endpoint = f"{self.user_endpoint}/register"
        
        logger.info(f"Registering new user: {user_data.get('email', 'N/A')}")
        
        response = self.post(endpoint, json_data=user_data, expected_status=expected_status)
        response_data = self.get_response_json(response)
        
        # Validate successful registration response
        if expected_status == 201:
            self._validate_registration_response(response_data)
            
            # Set auth token if provided
            if "token" in response_data:
                self.set_auth_token(response_data["token"])
                logger.info(f"User registration successful: {user_data.get('email', 'N/A')}")
        
        return response_data
    
    @allure.step("Register user with duplicate email: {user_data.get('email', 'N/A')}")
    def register_user_with_duplicate_email(self, user_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Test user registration with duplicate email (negative test case).
        
        This method is specifically designed for negative testing scenarios where
        you want to verify that the API properly rejects duplicate email addresses
        during user registration. It automatically sets the expected status to 409 (Conflict).
        
        Args:
            user_data (Dict[str, Any]): User registration data with duplicate email
                - email: Email address that already exists in the system
                - password: Password for the registration attempt
                - Any other registration fields
                
        Returns:
            Dict[str, Any]: Error response from the API containing conflict details
            
        Example:
            # Test duplicate email registration
            user_data = {"email": "existing@example.com", "password": "password123"}
            error_response = user_api.register_user_with_duplicate_email(user_data)
            assert error_response["statusCode"] == 409
            assert "already exists" in error_response["message"]
        """
        return self.register_user(user_data, expected_status=409)
    
    @allure.step("Register user with invalid data")
    def register_user_with_invalid_data(self, user_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Test user registration with invalid data (validation test case).
        
        This method tests the API's input validation by sending invalid or
        incomplete user registration data. It's useful for verifying that
        the API properly validates required fields and data formats.
        
        Args:
            user_data (Dict[str, Any]): Invalid user registration data such as:
                - Missing required fields (email, password)
                - Invalid email format
                - Password that doesn't meet requirements
                - Invalid data types for fields
                
        Returns:
            Dict[str, Any]: Validation error response from the API
            
        Example:
            # Test invalid email format
            invalid_data = {"email": "invalid-email", "password": "pass"}
            validation_error = user_api.register_user_with_invalid_data(invalid_data)
            assert validation_error["statusCode"] == 400
            assert "email" in validation_error["errors"]
        """
        return self.register_user(user_data, expected_status=400)
    
    # ==================== USER PROFILE MANAGEMENT ====================
    
    @allure.step("Get user by ID: {user_id}")
    def get_user_by_id(self, user_id: str, token: Optional[str] = None, expected_status: int = 200) -> Dict[str, Any]:
        """
        Retrieve user information by user ID.
        
        Fetches detailed user information for a specific user by their unique
        identifier. This method requires appropriate permissions to access
        other users' data (typically admin or manager roles).
        
        Args:
            user_id (str): Unique user identifier (UUID or numeric ID)
            token (str, optional): Authentication token (uses session token if not provided)
            expected_status (int): Expected HTTP status code (default: 200 for success)
            
        Returns:
            Dict[str, Any]: User profile data containing:
                - id: Unique user identifier
                - email: User's email address
                - name: User's full name
                - phone: User's phone number (if available)
                - company: User's company name (if available)
                - role: User's role in the system
                - status: User's account status (active, inactive, etc.)
                - createdAt: Account creation timestamp
                - Any additional user fields returned by the API
                
        Example:
            # Get user details by ID
            user_details = user_api.get_user_by_id("user123", token)
            print(f"User: {user_details['name']} ({user_details['email']})")
            print(f"Role: {user_details['role']}")
            print(f"Status: {user_details['status']}")
            
            # Test access to non-existent user
            try:
                user_api.get_user_by_id("nonexistent", token, expected_status=404)
            except AssertionError:
                print("User not found as expected")
        """
        endpoint = f"{self.user_endpoint}/{user_id}"
        
        # Use provided token or session token
        if token:
            self.set_auth_token(token)
        
        logger.info(f"Retrieving user details for ID: {user_id}")
        
        response = self.get(endpoint, expected_status=expected_status)
        response_data = self.get_response_json(response)
        
        return response_data
    
    @allure.step("Get current user profile")
    def get_current_user(self, token: Optional[str] = None, expected_status: int = 200) -> Dict[str, Any]:
        """
        Retrieve current authenticated user's profile.
        
        Fetches the profile information for the currently authenticated user.
        This method is typically used to get the logged-in user's own profile
        data without needing to know their user ID.
        
        Args:
            token (str, optional): Authentication token (uses session token if not provided)
            expected_status (int): Expected HTTP status code (default: 200 for success)
            
        Returns:
            Dict[str, Any]: Current user's profile data containing:
                - id: Unique user identifier
                - email: User's email address
                - name: User's full name
                - phone: User's phone number (if available)
                - company: User's company name (if available)
                - role: User's role in the system
                - status: User's account status
                - preferences: User's preferences and settings
                - Any additional profile fields
                
        Example:
            # Get current user's profile
            profile = user_api.get_current_user()
            print(f"Welcome back, {profile['name']}!")
            print(f"Your role: {profile['role']}")
            
            # Check user status
            if profile['status'] == 'active':
                print("Your account is active")
            else:
                print("Your account needs attention")
        """
        endpoint = f"{self.user_endpoint}/me"
        
        # Use provided token or session token
        if token:
            self.set_auth_token(token)
        
        logger.info("Retrieving current user profile")
        
        response = self.get(endpoint, expected_status=expected_status)
        response_data = self.get_response_json(response)
        
        return response_data
    
    @allure.step("Update user profile for ID: {user_id}")
    def update_user_profile(self, user_id: str, profile_data: Dict[str, Any], 
                           token: Optional[str] = None, expected_status: int = 200) -> Dict[str, Any]:
        """
        Update user profile information.
        
        Updates the profile information for a specific user. This method allows
        updating various user fields such as name, phone, company, and other
        profile-related information. Only the fields included in profile_data
        will be updated; other fields remain unchanged.
        
        Args:
            user_id (str): Unique user identifier (UUID or numeric ID)
            profile_data (Dict[str, Any]): Profile data to update containing:
                - name: User's full name (optional)
                - phone: User's phone number (optional)
                - company: User's company name (optional)
                - role: User's role in the system (optional, may require admin privileges)
                - Any other updatable profile fields
            token (str, optional): Authentication token (uses session token if not provided)
            expected_status (int): Expected HTTP status code (default: 200 for success)
            
        Returns:
            Dict[str, Any]: Updated user profile data (complete profile after update)
            
        Example:
            # Update user profile
            update_data = {
                "name": "John Doe",
                "phone": "+1234567890",
                "company": "Example Corp"
            }
            updated_user = user_api.update_user_profile("user123", update_data, token)
            
            # Verify update was successful
            assert updated_user["name"] == "John Doe"
            assert updated_user["phone"] == "+1234567890"
            assert updated_user["company"] == "Example Corp"
            
            # Update only specific fields
            partial_update = {"phone": "+9876543210"}
            updated_user = user_api.update_user_profile("user123", partial_update, token)
        """
        endpoint = f"{self.user_endpoint}/{user_id}"
        
        # Use provided token or session token
        if token:
            self.set_auth_token(token)
        
        logger.info(f"Updating user profile for ID: {user_id}")
        logger.info(f"Update data: {profile_data}")
        
        response = self.put(endpoint, json_data=profile_data, expected_status=expected_status)
        response_data = self.get_response_json(response)
        
        return response_data
    
    @allure.step("Update current user profile")
    def update_current_user_profile(self, profile_data: Dict[str, Any], 
                                   token: Optional[str] = None, expected_status: int = 200) -> Dict[str, Any]:
        """
        Update current authenticated user's profile.
        
        Updates the profile information for the currently authenticated user.
        This method is typically used when users want to update their own
        profile information without needing to know their user ID.
        
        Args:
            profile_data (Dict[str, Any]): Profile data to update containing:
                - name: User's full name (optional)
                - phone: User's phone number (optional)
                - company: User's company name (optional)
                - Any other updatable profile fields
            token (str, optional): Authentication token (uses session token if not provided)
            expected_status (int): Expected HTTP status code (default: 200 for success)
            
        Returns:
            Dict[str, Any]: Updated user profile data (complete profile after update)
            
        Example:
            # Update current user's profile
            update_data = {
                "name": "Jane Smith",
                "phone": "+1234567890"
            }
            updated_profile = user_api.update_current_user_profile(update_data)
            
            # Verify update was successful
            assert updated_profile["name"] == "Jane Smith"
            print("Profile updated successfully!")
        """
        endpoint = f"{self.user_endpoint}/me"
        
        # Use provided token or session token
        if token:
            self.set_auth_token(token)
        
        logger.info("Updating current user profile")
        logger.info(f"Update data: {profile_data}")
        
        response = self.put(endpoint, json_data=profile_data, expected_status=expected_status)
        response_data = self.get_response_json(response)
        
        return response_data
    
    # ==================== USER SEARCH AND LISTING ====================
    
    @allure.step("Get all users")
    def get_all_users(self, params: Optional[Dict[str, Any]] = None, token: Optional[str] = None, 
                     expected_status: int = 200) -> Dict[str, Any]:
        """
        Retrieve list of all users (admin function).
        
        Fetches a paginated list of all users in the system. This method is
        typically restricted to administrators or users with appropriate
        permissions. Supports filtering, sorting, and pagination.
        
        Args:
            params (Dict[str, Any], optional): Query parameters for filtering/pagination:
                - page: Page number (default: 1)
                - limit: Number of users per page (default: 10, max: 100)
                - role: Filter by user role (e.g., "admin", "user", "manager")
                - status: Filter by user status (e.g., "active", "inactive")
                - search: Search term for name or email
                - sortBy: Field to sort by (e.g., "name", "email", "createdAt")
                - sortOrder: Sort order ("asc" or "desc")
            token (str, optional): Authentication token (uses session token if not provided)
            expected_status (int): Expected HTTP status code (default: 200 for success)
            
        Returns:
            Dict[str, Any]: Paginated users response containing:
                - users: List of user objects
                - page: Current page number
                - limit: Number of users per page
                - total: Total number of users
                - totalPages: Total number of pages
                - Any additional pagination metadata
                
        Example:
            # Get all users (first page)
            response = user_api.get_all_users(token)
            users = response["users"]
            print(f"Found {response['total']} users")
            
            # Get users with pagination
            params = {"page": 2, "limit": 20}
            response = user_api.get_all_users(params, token)
            
            # Filter users by role
            params = {"role": "admin", "status": "active"}
            admins = user_api.get_all_users(params, token)
            
            # Search users
            params = {"search": "john", "sortBy": "name", "sortOrder": "asc"}
            search_results = user_api.get_all_users(params, token)
        """
        endpoint = self.user_endpoint
        
        # Use provided token or session token
        if token:
            self.set_auth_token(token)
        
        logger.info("Retrieving all users")
        if params:
            logger.info(f"Query parameters: {params}")
        
        response = self.get(endpoint, params=params, expected_status=expected_status)
        response_data = self.get_response_json(response)
        
        return response_data
    
    @allure.step("Search users with query: {search_query}")
    def search_users(self, search_query: str, params: Optional[Dict[str, Any]] = None, 
                    token: Optional[str] = None, expected_status: int = 200) -> Dict[str, Any]:
        """
        Search users by name, email, or other criteria.
        
        Performs a search across user data using the provided search query.
        This method is useful for finding specific users based on partial
        matches of their name, email, or other searchable fields.
        
        Args:
            search_query (str): Search term to find users (e.g., "john", "example.com")
            params (Dict[str, Any], optional): Additional query parameters:
                - page: Page number for pagination
                - limit: Number of results per page
                - role: Filter by user role
                - status: Filter by user status
                - sortBy: Field to sort results by
                - sortOrder: Sort order ("asc" or "desc")
            token (str, optional): Authentication token (uses session token if not provided)
            expected_status (int): Expected HTTP status code (default: 200 for success)
            
        Returns:
            Dict[str, Any]: Search results with pagination info containing:
                - users: List of matching user objects
                - page: Current page number
                - limit: Number of results per page
                - total: Total number of matching users
                - totalPages: Total number of pages
                - query: The search query that was used
                
        Example:
            # Search for users by name
            results = user_api.search_users("john", token)
            print(f"Found {results['total']} users matching 'john'")
            
            # Search with additional filters
            params = {"role": "admin", "limit": 5}
            admin_results = user_api.search_users("manager", params, token)
            
            # Search by email domain
            email_results = user_api.search_users("@example.com", token)
        """
        endpoint = f"{self.user_endpoint}/search"
        
        # Use provided token or session token
        if token:
            self.set_auth_token(token)
        
        # Prepare query parameters
        search_params = {"q": search_query}
        if params:
            search_params.update(params)
        
        logger.info(f"Searching users with query: {search_query}")
        
        response = self.get(endpoint, params=search_params, expected_status=expected_status)
        response_data = self.get_response_json(response)
        
        return response_data
    
    # ==================== USER STATUS MANAGEMENT ====================
    
    @allure.step("Activate user account: {user_id}")
    def activate_user(self, user_id: str, token: Optional[str] = None, expected_status: int = 200) -> Dict[str, Any]:
        """
        Activate a user account (admin function).
        
        Activates a previously deactivated or pending user account. This method
        is typically restricted to administrators or users with appropriate
        permissions. Once activated, the user can log in and access the system.
        
        Args:
            user_id (str): Unique user identifier (UUID or numeric ID)
            token (str, optional): Authentication token (uses session token if not provided)
            expected_status (int): Expected HTTP status code (default: 200 for success)
            
        Returns:
            Dict[str, Any]: Activation response containing:
                - message: Success message
                - user: Updated user object with new status
                - Any additional activation details
                
        Example:
            # Activate a user account
            response = user_api.activate_user("user123", admin_token)
            assert response["user"]["status"] == "active"
            print("User account activated successfully")
            
            # Test activating already active user
            try:
                user_api.activate_user("active_user", admin_token, expected_status=400)
            except AssertionError:
                print("User is already active")
        """
        endpoint = f"{self.user_endpoint}/{user_id}/activate"
        
        # Use provided token or session token
        if token:
            self.set_auth_token(token)
        
        logger.info(f"Activating user account: {user_id}")
        
        response = self.post(endpoint, expected_status=expected_status)
        response_data = self.get_response_json(response)
        
        return response_data
    
    @allure.step("Deactivate user account: {user_id}")
    def deactivate_user(self, user_id: str, token: Optional[str] = None, expected_status: int = 200) -> Dict[str, Any]:
        """
        Deactivate a user account (admin function).
        
        Deactivates an active user account. This method is typically restricted
        to administrators or users with appropriate permissions. Once deactivated,
        the user cannot log in or access the system until reactivated.
        
        Args:
            user_id (str): Unique user identifier (UUID or numeric ID)
            token (str, optional): Authentication token (uses session token if not provided)
            expected_status (int): Expected HTTP status code (default: 200 for success)
            
        Returns:
            Dict[str, Any]: Deactivation response containing:
                - message: Success message
                - user: Updated user object with new status
                - Any additional deactivation details
                
        Example:
            # Deactivate a user account
            response = user_api.deactivate_user("user123", admin_token)
            assert response["user"]["status"] == "inactive"
            print("User account deactivated successfully")
            
            # Test deactivating already inactive user
            try:
                user_api.deactivate_user("inactive_user", admin_token, expected_status=400)
            except AssertionError:
                print("User is already inactive")
        """
        endpoint = f"{self.user_endpoint}/{user_id}/deactivate"
        
        # Use provided token or session token
        if token:
            self.set_auth_token(token)
        
        logger.info(f"Deactivating user account: {user_id}")
        
        response = self.post(endpoint, expected_status=expected_status)
        response_data = self.get_response_json(response)
        
        return response_data
    
    @allure.step("Delete user account: {user_id}")
    def delete_user(self, user_id: str, token: Optional[str] = None, expected_status: int = 204) -> None:
        """
        Delete a user account permanently (admin function).
        
        Permanently deletes a user account from the system. This action is
        irreversible and will remove all user data. This method is typically
        restricted to administrators or users with appropriate permissions.
        
        Args:
            user_id (str): Unique user identifier (UUID or numeric ID)
            token (str, optional): Authentication token (uses session token if not provided)
            expected_status (int): Expected HTTP status code (default: 204 for no content)
            
        Example:
            # Delete a user account
            user_api.delete_user("user123", admin_token)
            print("User account deleted successfully")
            
            # Test deleting non-existent user
            try:
                user_api.delete_user("nonexistent", admin_token, expected_status=404)
            except AssertionError:
                print("User not found")
        """
        endpoint = f"{self.user_endpoint}/{user_id}"
        
        # Use provided token or session token
        if token:
            self.set_auth_token(token)
        
        logger.info(f"Deleting user account: {user_id}")
        
        response = self.delete(endpoint, expected_status=expected_status)
        
        # DELETE requests typically don't return content
        logger.info(f"User account deleted: {user_id}")
    
    # ==================== USER PREFERENCES ====================
    
    @allure.step("Get user preferences")
    def get_user_preferences(self, user_id: str, token: Optional[str] = None, 
                            expected_status: int = 200) -> Dict[str, Any]:
        """
        Retrieve user preferences and settings.
        
        Fetches the preferences and settings for a specific user. This includes
        user-specific configurations, notification preferences, UI settings,
        and other customizable options.
        
        Args:
            user_id (str): Unique user identifier (UUID or numeric ID)
            token (str, optional): Authentication token (uses session token if not provided)
            expected_status (int): Expected HTTP status code (default: 200 for success)
            
        Returns:
            Dict[str, Any]: User preferences data containing:
                - notifications: Notification preferences (email, SMS, push)
                - theme: UI theme preference (light, dark, auto)
                - language: Language preference
                - timezone: Timezone preference
                - privacy: Privacy settings
                - Any other user-specific preferences
                
        Example:
            # Get user preferences
            preferences = user_api.get_user_preferences("user123", token)
            print(f"User theme: {preferences['theme']}")
            print(f"Language: {preferences['language']}")
            
            # Check notification settings
            if preferences['notifications']['email']:
                print("Email notifications are enabled")
        """
        endpoint = f"{self.user_endpoint}/{user_id}/preferences"
        
        # Use provided token or session token
        if token:
            self.set_auth_token(token)
        
        logger.info(f"Retrieving user preferences for ID: {user_id}")
        
        response = self.get(endpoint, expected_status=expected_status)
        response_data = self.get_response_json(response)
        
        return response_data
    
    @allure.step("Update user preferences")
    def update_user_preferences(self, user_id: str, preferences: Dict[str, Any], 
                               token: Optional[str] = None, expected_status: int = 200) -> Dict[str, Any]:
        """
        Update user preferences and settings.
        
        Updates the preferences and settings for a specific user. This method
        allows users to customize their experience by modifying notification
        settings, UI preferences, language, timezone, and other options.
        
        Args:
            user_id (str): Unique user identifier (UUID or numeric ID)
            preferences (Dict[str, Any]): Preferences data to update containing:
                - notifications: Notification preferences object
                - theme: UI theme preference ("light", "dark", "auto")
                - language: Language preference (e.g., "en", "es", "fr")
                - timezone: Timezone preference (e.g., "UTC", "America/New_York")
                - privacy: Privacy settings object
                - Any other updatable preferences
            token (str, optional): Authentication token (uses session token if not provided)
            expected_status (int): Expected HTTP status code (default: 200 for success)
            
        Returns:
            Dict[str, Any]: Updated preferences data (complete preferences after update)
            
        Example:
            # Update user preferences
            new_preferences = {
                "theme": "dark",
                "language": "en",
                "notifications": {
                    "email": True,
                    "sms": False,
                    "push": True
                }
            }
            updated_prefs = user_api.update_user_preferences("user123", new_preferences, token)
            
            # Verify update was successful
            assert updated_prefs["theme"] == "dark"
            assert updated_prefs["notifications"]["email"] == True
        """
        endpoint = f"{self.user_endpoint}/{user_id}/preferences"
        
        # Use provided token or session token
        if token:
            self.set_auth_token(token)
        
        logger.info(f"Updating user preferences for ID: {user_id}")
        logger.info(f"Preferences data: {preferences}")
        
        response = self.put(endpoint, json_data=preferences, expected_status=expected_status)
        response_data = self.get_response_json(response)
        
        return response_data
    
    # ==================== VALIDATION METHODS ====================
    
    def _validate_registration_response(self, response_data: Dict[str, Any]) -> None:
        """
        Validate user registration response structure.
        
        Internal method that validates the structure of registration response data.
        Ensures that all required fields (user object with id and email, token)
        are present in the response. Raises AssertionError if validation fails.
        
        This method is called automatically by the register_user() method for
        successful registration responses (status 201).
        
        Args:
            response_data (Dict[str, Any]): Registration response data to validate
            
        Raises:
            AssertionError: If required fields are missing from the response
            
        Example:
            # This method is called internally, but you can test it directly:
            try:
                user_api._validate_registration_response({
                    "user": {"id": "123", "email": "test@example.com"},
                    "token": "auth-token-123"
                })
                print("Registration validation passed")
            except AssertionError as e:
                print(f"Registration validation failed: {e}")
        """
        required_keys = ["user", "token"]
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
        
        logger.info("Registration response validation passed")
    
    # ==================== UTILITY METHODS ====================
    
    def get_user_id_from_registration(self, registration_response: Dict[str, Any]) -> str:
        """
        Extract user ID from registration response.
        
        Utility method to safely extract the user ID from a registration response.
        This is useful when you need to store or use the user ID separately
        from the full registration response.
        
        Args:
            registration_response (Dict[str, Any]): Registration response data containing user info
            
        Returns:
            str: User ID
            
        Raises:
            KeyError: If user ID is not found in the response
            
        Example:
            # Extract user ID from registration
            registration = user_api.register_user(user_data)
            user_id = user_api.get_user_id_from_registration(registration)
            
            # Use user ID for other operations
            user_details = user_api.get_user_by_id(user_id, token)
        """
        if "user" in registration_response and "id" in registration_response["user"]:
            return registration_response["user"]["id"]
        else:
            raise KeyError("User ID not found in registration response")
    
    def get_users_from_list_response(self, list_response: Dict[str, Any]) -> List[Dict[str, Any]]:
        """
        Extract users list from paginated response.
        
        Utility method to safely extract the list of users from a paginated
        response. Handles different response structures where the users list
        might be under "users" or "data" key.
        
        Args:
            list_response (Dict[str, Any]): Paginated users response data
            
        Returns:
            List[Dict[str, Any]]: List of user objects
            
        Raises:
            KeyError: If users list is not found in the response
            
        Example:
            # Extract users from paginated response
            response = user_api.get_all_users(params, token)
            users = user_api.get_users_from_list_response(response)
            
            # Process each user
            for user in users:
                print(f"User: {user['name']} ({user['email']})")
        """
        if "users" in list_response:
            return list_response["users"]
        elif "data" in list_response:
            return list_response["data"]
        else:
            raise KeyError("Users list not found in response")
    
    def get_pagination_info(self, list_response: Dict[str, Any]) -> Dict[str, Any]:
        """
        Extract pagination information from response.
        
        Utility method to extract pagination metadata from a paginated response.
        This is useful for implementing pagination controls or understanding
        the current page status.
        
        Args:
            list_response (Dict[str, Any]): Paginated response data
            
        Returns:
            Dict[str, Any]: Pagination information containing:
                - page: Current page number
                - limit: Number of items per page
                - total: Total number of items
                - totalPages: Total number of pages
                - Any additional pagination metadata
                
        Example:
            # Get pagination info
            response = user_api.get_all_users(params, token)
            pagination = user_api.get_pagination_info(response)
            
            print(f"Page {pagination['page']} of {pagination['totalPages']}")
            print(f"Showing {pagination['limit']} of {pagination['total']} users")
            
            # Check if there are more pages
            if pagination['page'] < pagination['totalPages']:
                print("There are more pages available")
        """
        pagination_keys = ["page", "limit", "total", "totalPages"]
        pagination_info = {}
        
        for key in pagination_keys:
            if key in list_response:
                pagination_info[key] = list_response[key]
        
        return pagination_info 