"""
Base API Class for Partner Portal API Testing

This module provides a comprehensive base class for API testing with the following features:
- HTTP method wrappers (GET, POST, PUT, DELETE, PATCH)
- Automatic Allure reporting integration
- Request/response logging and validation
- Error handling and retry logic
- Session management
- Authentication token handling
- Response validation utilities

Author: QA Automation Team
Date: 2024
"""

import requests
import allure
import json
import time
from typing import Dict, Any, Optional, Union, List
from requests.exceptions import RequestException
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class BaseAPI:
    """
    Base API class providing common functionality for all API testing operations.
    
    This class serves as the foundation for all API page objects and provides:
    - Session management with automatic cookie/token handling
    - HTTP method wrappers with built-in error handling
    - Allure reporting integration for detailed test reporting
    - Response validation and assertion utilities
    - Request/response logging for debugging
    
    Attributes:
        base_url (str): Base URL for the API endpoints
        session (requests.Session): HTTP session for maintaining cookies/tokens
        timeout (int): Default timeout for API requests in seconds
        max_retries (int): Maximum number of retries for failed requests
        retry_delay (int): Delay between retries in seconds
    """
    
    def __init__(self, base_url: str, headers: Optional[Dict[str, str]] = None, timeout: int = 30, 
                 max_retries: int = 3, retry_delay: int = 1):
        """
        Initialize the BaseAPI class.
        
        Args:
            base_url (str): Base URL for the API (e.g., 'https://api.example.com')
            headers (Dict[str, str], optional): Default headers for all requests
            timeout (int): Request timeout in seconds (default: 30)
            max_retries (int): Maximum retry attempts for failed requests (default: 3)
            retry_delay (int): Delay between retries in seconds (default: 1)
        """
        self.base_url = base_url.rstrip('/')
        self.session = requests.Session()
        self.timeout = timeout
        self.max_retries = max_retries
        self.retry_delay = retry_delay
        
        # Set default headers
        default_headers = {
            'Content-Type': 'application/json',
            'Accept': 'application/json',
            'User-Agent': 'PartnerPortal-API-Test/1.0'
        }
        
        if headers:
            default_headers.update(headers)
        
        self.session.headers.update(default_headers)
        logger.info(f"Initialized BaseAPI with base_url: {self.base_url}")
    
    # ==================== HTTP METHOD WRAPPERS ====================
    
    @allure.step("GET request to {endpoint}")
    def get(self, endpoint: str, params: Optional[Dict] = None, headers: Optional[Dict] = None, 
            expected_status: int = 200, **kwargs) -> requests.Response:
        """
        Perform a GET request to the specified endpoint.
        
        This method wraps the HTTP GET request with:
        - Automatic retry logic for failed requests
        - Allure reporting for test documentation
        - Request/response logging
        - Status code validation
        
        Args:
            endpoint (str): API endpoint path (e.g., '/users/profile')
            params (Dict, optional): Query parameters for the request
            headers (Dict, optional): Additional headers for this request
            expected_status (int): Expected HTTP status code (default: 200)
            **kwargs: Additional arguments to pass to requests.get()
            
        Returns:
            requests.Response: The HTTP response object
            
        Raises:
            requests.RequestException: If the request fails after all retries
            AssertionError: If the response status doesn't match expected_status
        """
        url = f"{self.base_url}{endpoint}"
        
        # Log request details
        logger.info(f"GET Request: {url}")
        if params:
            logger.info(f"Query Parameters: {params}")
        
        # Attach request details to Allure
        allure.attach(f"GET {url}", "Request URL", allure.attachment_type.TEXT)
        if params:
            allure.attach(json.dumps(params, indent=2), "Query Parameters", allure.attachment_type.JSON)
        
        # Perform request with retry logic
        response = self._make_request_with_retry(
            method='GET',
            url=url,
            params=params,
            headers=headers,
            **kwargs
        )
        
        # Validate response
        self._validate_response(response, expected_status)
        
        return response
    
    @allure.step("POST request to {endpoint}")
    def post(self, endpoint: str, data: Optional[Dict] = None, json_data: Optional[Dict] = None, 
             headers: Optional[Dict] = None, expected_status: int = 201, **kwargs) -> requests.Response:
        """
        Perform a POST request to the specified endpoint.
        
        This method wraps the HTTP POST request with:
        - Support for both form data and JSON payloads
        - Automatic retry logic for failed requests
        - Allure reporting for test documentation
        - Request/response logging
        - Status code validation
        
        Args:
            endpoint (str): API endpoint path (e.g., '/users')
            data (Dict, optional): Form data for the request
            json_data (Dict, optional): JSON data for the request
            headers (Dict, optional): Additional headers for this request
            expected_status (int): Expected HTTP status code (default: 201)
            **kwargs: Additional arguments to pass to requests.post()
            
        Returns:
            requests.Response: The HTTP response object
            
        Raises:
            requests.RequestException: If the request fails after all retries
            AssertionError: If the response status doesn't match expected_status
        """
        url = f"{self.base_url}{endpoint}"
        
        # Log request details
        logger.info(f"POST Request: {url}")
        if json_data:
            logger.info(f"JSON Payload: {json_data}")
        if data:
            logger.info(f"Form Data: {data}")
        
        # Attach request details to Allure
        allure.attach(f"POST {url}", "Request URL", allure.attachment_type.TEXT)
        if json_data:
            allure.attach(json.dumps(json_data, indent=2), "JSON Payload", allure.attachment_type.JSON)
        if data:
            allure.attach(json.dumps(data, indent=2), "Form Data", allure.attachment_type.JSON)
        
        # Perform request with retry logic
        response = self._make_request_with_retry(
            method='POST',
            url=url,
            data=data,
            json=json_data,
            headers=headers,
            **kwargs
        )
        
        # Validate response
        self._validate_response(response, expected_status)
        
        return response
    
    @allure.step("PUT request to {endpoint}")
    def put(self, endpoint: str, data: Optional[Dict] = None, json_data: Optional[Dict] = None, 
            headers: Optional[Dict] = None, expected_status: int = 200, **kwargs) -> requests.Response:
        """
        Perform a PUT request to the specified endpoint.
        
        Args:
            endpoint (str): API endpoint path
            data (Dict, optional): Form data for the request
            json_data (Dict, optional): JSON data for the request
            headers (Dict, optional): Additional headers for this request
            expected_status (int): Expected HTTP status code (default: 200)
            **kwargs: Additional arguments to pass to requests.put()
            
        Returns:
            requests.Response: The HTTP response object
        """
        url = f"{self.base_url}{endpoint}"
        
        logger.info(f"PUT Request: {url}")
        if json_data:
            logger.info(f"JSON Payload: {json_data}")
        
        allure.attach(f"PUT {url}", "Request URL", allure.attachment_type.TEXT)
        if json_data:
            allure.attach(json.dumps(json_data, indent=2), "JSON Payload", allure.attachment_type.JSON)
        
        response = self._make_request_with_retry(
            method='PUT',
            url=url,
            data=data,
            json=json_data,
            headers=headers,
            **kwargs
        )
        
        self._validate_response(response, expected_status)
        return response
    
    @allure.step("DELETE request to {endpoint}")
    def delete(self, endpoint: str, headers: Optional[Dict] = None, 
               expected_status: int = 204, **kwargs) -> requests.Response:
        """
        Perform a DELETE request to the specified endpoint.
        
        Args:
            endpoint (str): API endpoint path
            headers (Dict, optional): Additional headers for this request
            expected_status (int): Expected HTTP status code (default: 204)
            **kwargs: Additional arguments to pass to requests.delete()
            
        Returns:
            requests.Response: The HTTP response object
        """
        url = f"{self.base_url}{endpoint}"
        
        logger.info(f"DELETE Request: {url}")
        allure.attach(f"DELETE {url}", "Request URL", allure.attachment_type.TEXT)
        
        response = self._make_request_with_retry(
            method='DELETE',
            url=url,
            headers=headers,
            **kwargs
        )
        
        self._validate_response(response, expected_status)
        return response
    
    @allure.step("PATCH request to {endpoint}")
    def patch(self, endpoint: str, data: Optional[Dict] = None, json_data: Optional[Dict] = None, 
              headers: Optional[Dict] = None, expected_status: int = 200, **kwargs) -> requests.Response:
        """
        Perform a PATCH request to the specified endpoint.
        
        Args:
            endpoint (str): API endpoint path
            data (Dict, optional): Form data for the request
            json_data (Dict, optional): JSON data for the request
            headers (Dict, optional): Additional headers for this request
            expected_status (int): Expected HTTP status code (default: 200)
            **kwargs: Additional arguments to pass to requests.patch()
            
        Returns:
            requests.Response: The HTTP response object
        """
        url = f"{self.base_url}{endpoint}"
        
        logger.info(f"PATCH Request: {url}")
        if json_data:
            logger.info(f"JSON Payload: {json_data}")
        
        allure.attach(f"PATCH {url}", "Request URL", allure.attachment_type.TEXT)
        if json_data:
            allure.attach(json.dumps(json_data, indent=2), "JSON Payload", allure.attachment_type.JSON)
        
        response = self._make_request_with_retry(
            method='PATCH',
            url=url,
            data=data,
            json=json_data,
            headers=headers,
            **kwargs
        )
        
        self._validate_response(response, expected_status)
        return response
    
    # ==================== UTILITY METHODS ====================
    
    def _make_request_with_retry(self, method: str, url: str, **kwargs) -> requests.Response:
        """
        Make HTTP request with automatic retry logic.
        
        This method implements exponential backoff retry strategy for handling
        temporary network issues or server overload.
        
        Args:
            method (str): HTTP method (GET, POST, PUT, DELETE, PATCH)
            url (str): Full URL for the request
            **kwargs: Additional arguments for the request
            
        Returns:
            requests.Response: The HTTP response object
            
        Raises:
            requests.RequestException: If all retry attempts fail
        """
        last_exception = RequestException("Request failed after all retry attempts")
        
        for attempt in range(self.max_retries + 1):
            try:
                response = self.session.request(
                    method=method,
                    url=url,
                    timeout=self.timeout,
                    **kwargs
                )
                
                # Log response details
                logger.info(f"Response Status: {response.status_code}")
                logger.info(f"Response Headers: {dict(response.headers)}")
                
                # Attach response to Allure
                allure.attach(str(response.status_code), "Response Status", allure.attachment_type.TEXT)
                allure.attach(json.dumps(dict(response.headers), indent=2), "Response Headers", allure.attachment_type.JSON)
                
                # Try to attach response body
                try:
                    response_json = response.json()
                    allure.attach(json.dumps(response_json, indent=2), "Response Body", allure.attachment_type.JSON)
                except json.JSONDecodeError:
                    allure.attach(response.text, "Response Body", allure.attachment_type.TEXT)
                
                return response
                
            except RequestException as e:
                last_exception = e
                logger.warning(f"Request attempt {attempt + 1} failed: {str(e)}")
                
                if attempt < self.max_retries:
                    time.sleep(self.retry_delay * (2 ** attempt))  # Exponential backoff
                    logger.info(f"Retrying request in {self.retry_delay * (2 ** attempt)} seconds...")
                else:
                    logger.error(f"All {self.max_retries + 1} request attempts failed")
                    raise last_exception
        
        # This line should never be reached, but satisfies the linter
        raise last_exception
    
    def _validate_response(self, response: requests.Response, expected_status: int) -> None:
        """
        Validate HTTP response status code.
        
        Args:
            response (requests.Response): The HTTP response to validate
            expected_status (int): Expected HTTP status code
            
        Raises:
            AssertionError: If the response status doesn't match expected_status
        """
        try:
            assert response.status_code == expected_status, \
                f"Expected status {expected_status}, but got {response.status_code}"
        except AssertionError as e:
            logger.error(f"Response validation failed: {str(e)}")
            logger.error(f"Response body: {response.text}")
            raise
    
    def set_auth_token(self, token: str, token_type: str = "Bearer") -> None:
        """
        Set authentication token for subsequent requests.
        
        Args:
            token (str): Authentication token
            token_type (str): Token type (Bearer, Basic, etc.)
        """
        auth_header = f"{token_type} {token}"
        self.session.headers.update({"Authorization": auth_header})
        logger.info(f"Set authentication token: {token_type} {token[:10]}...")
    
    def clear_auth_token(self) -> None:
        """Remove authentication token from session headers."""
        if "Authorization" in self.session.headers:
            del self.session.headers["Authorization"]
            logger.info("Cleared authentication token")
    
    def set_custom_header(self, key: str, value: str) -> None:
        """
        Set a custom header for all subsequent requests.
        
        Args:
            key (str): Header name
            value (str): Header value
        """
        self.session.headers.update({key: value})
        logger.info(f"Set custom header: {key}: {value}")
    
    def get_response_json(self, response: requests.Response) -> Dict:
        """
        Safely extract JSON from response.
        
        Args:
            response (requests.Response): HTTP response object
            
        Returns:
            Dict: Parsed JSON response
            
        Raises:
            json.JSONDecodeError: If response is not valid JSON
        """
        try:
            return response.json()
        except json.JSONDecodeError as e:
            logger.error(f"Failed to parse JSON response: {str(e)}")
            logger.error(f"Response text: {response.text}")
            raise
    
    def assert_response_contains(self, response: requests.Response, expected_data: Dict) -> None:
        """
        Assert that response contains expected data.
        
        Args:
            response (requests.Response): HTTP response object
            expected_data (Dict): Expected data to find in response
            
        Raises:
            AssertionError: If expected data is not found in response
        """
        response_data = self.get_response_json(response)
        
        for key, value in expected_data.items():
            assert key in response_data, f"Key '{key}' not found in response"
            assert response_data[key] == value, \
                f"Expected '{key}' to be '{value}', but got '{response_data[key]}'"
        
        logger.info(f"Response validation passed for keys: {list(expected_data.keys())}")
    
    def assert_response_has_keys(self, response: requests.Response, required_keys: List[str]) -> None:
        """
        Assert that response contains all required keys.
        
        Args:
            response (requests.Response): HTTP response object
            required_keys (List[str]): List of required keys
            
        Raises:
            AssertionError: If any required key is missing
        """
        response_data = self.get_response_json(response)
        
        for key in required_keys:
            assert key in response_data, f"Required key '{key}' not found in response"
        
        logger.info(f"Response contains all required keys: {required_keys}")
    
    def get_response_header(self, response: requests.Response, header_name: str) -> Optional[str]:
        """
        Get a specific header value from response.
        
        Args:
            response (requests.Response): HTTP response object
            header_name (str): Name of the header to retrieve
            
        Returns:
            Optional[str]: Header value or None if not found
        """
        return response.headers.get(header_name)
    
    def wait_for_condition(self, condition_func, timeout: int = 30, interval: int = 1) -> bool:
        """
        Wait for a condition to be met (useful for polling APIs).
        
        Args:
            condition_func (callable): Function that returns True when condition is met
            timeout (int): Maximum time to wait in seconds
            interval (int): Time between checks in seconds
            
        Returns:
            bool: True if condition was met, False if timeout occurred
        """
        start_time = time.time()
        
        while time.time() - start_time < timeout:
            if condition_func():
                logger.info("Condition met within timeout period")
                return True
            time.sleep(interval)
        
        logger.warning(f"Condition not met within {timeout} seconds")
        return False 