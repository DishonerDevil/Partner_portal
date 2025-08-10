"""
API Utilities for Partner Portal Automation
"""
import json
import logging
import requests
from typing import Dict, Any, Optional, List
from requests.auth import HTTPBasicAuth
from ..constants.constants import API_ENDPOINTS, ENVIRONMENTS


from ..config.environments import get_base_url, get_api_base_url

class APIUtils:
    """Utility class for API operations"""
    
    def __init__(self, environment: str | None = None, base_url: Optional[str] = None):
        self.environment = environment
        self.base_url = base_url or get_base_url()
        self.session = requests.Session()
        self.logger = logging.getLogger(self.__class__.__name__)
        
        # Set default headers
        self.session.headers.update({
            'Content-Type': 'application/json',
            'Accept': 'application/json',
            'User-Agent': 'Partner-Portal-Automation/1.0'
        })
    
    def set_auth_token(self, token: str) -> None:
        """Set authentication token"""
        self.session.headers.update({'Authorization': f'Bearer {token}'})
    
    def set_basic_auth(self, username: str, password: str) -> None:
        """Set basic authentication"""
        self.session.auth = HTTPBasicAuth(username, password)
    
    def set_bearer_auth(self, token: str) -> None:
        """Set bearer token authentication"""
        self.session.headers.update({'Authorization': f'Bearer {token}'})
    
    def get(self, endpoint: str, params: Optional[Dict[str, Any]] = None, headers: Optional[Dict[str, str]] = None) -> requests.Response:
        """Make GET request"""
        # Ensure proper URL construction
        if endpoint.startswith('http'):
            url = endpoint
        else:
            # Ensure base_url doesn't end with slash and endpoint starts with slash
            base = self.base_url.rstrip('/')
            endpoint = endpoint.lstrip('/')
            url = f"{base}/{endpoint}"
        
        params = params or {}
        headers = headers or {}
        try:
            response = self.session.get(url, params=params, headers=headers)
            self.logger.info(f"GET {url} - Status: {response.status_code}")
            return response
        except Exception as e:
            self.logger.error(f"GET request failed for {url}: {str(e)}")
            raise
    
    def post(self, endpoint: str, data: Optional[Dict[str, Any]] = None, json_data: Optional[Dict[str, Any]] = None, 
             headers: Optional[Dict[str, str]] = None) -> requests.Response:
        """Make POST request"""
        # Ensure proper URL construction
        if endpoint.startswith('http'):
            url = endpoint
        else:
            # Ensure base_url doesn't end with slash and endpoint starts with slash
            base = self.base_url.rstrip('/')
            endpoint = endpoint.lstrip('/')
            url = f"{base}/{endpoint}"
        
        data = data or {}
        json_data = json_data or {}
        headers = headers or {}
        try:
            response = self.session.post(url, data=data, json=json_data, headers=headers)
            self.logger.info(f"POST {url} - Status: {response.status_code}")
            return response
        except Exception as e:
            self.logger.error(f"POST request failed for {url}: {str(e)}")
            raise
    
    def put(self, endpoint: str, data: Optional[Dict[str, Any]] = None, json_data: Optional[Dict[str, Any]] = None,
            headers: Optional[Dict[str, str]] = None) -> requests.Response:
        """Make PUT request"""
        # Ensure proper URL construction
        if endpoint.startswith('http'):
            url = endpoint
        else:
            # Ensure base_url doesn't end with slash and endpoint starts with slash
            base = self.base_url.rstrip('/')
            endpoint = endpoint.lstrip('/')
            url = f"{base}/{endpoint}"
        
        data = data or {}
        json_data = json_data or {}
        headers = headers or {}
        try:
            response = self.session.put(url, data=data, json=json_data, headers=headers)
            self.logger.info(f"PUT {url} - Status: {response.status_code}")
            return response
        except Exception as e:
            self.logger.error(f"PUT request failed for {url}: {str(e)}")
            raise
    
    def delete(self, endpoint: str, headers: Optional[Dict[str, str]] = None) -> requests.Response:
        """Make DELETE request"""
        # Ensure proper URL construction
        if endpoint.startswith('http'):
            url = endpoint
        else:
            # Ensure base_url doesn't end with slash and endpoint starts with slash
            base = self.base_url.rstrip('/')
            endpoint = endpoint.lstrip('/')
            url = f"{base}/{endpoint}"
        
        headers = headers or {}
        try:
            response = self.session.delete(url, headers=headers)
            self.logger.info(f"DELETE {url} - Status: {response.status_code}")
            return response
        except Exception as e:
            self.logger.error(f"DELETE request failed for {url}: {str(e)}")
            raise
    
    def patch(self, endpoint: str, data: Optional[Dict[str, Any]] = None, json_data: Optional[Dict[str, Any]] = None,
              headers: Optional[Dict[str, str]] = None) -> requests.Response:
        """Make PATCH request"""
        # Ensure proper URL construction
        if endpoint.startswith('http'):
            url = endpoint
        else:
            # Ensure base_url doesn't end with slash and endpoint starts with slash
            base = self.base_url.rstrip('/')
            endpoint = endpoint.lstrip('/')
            url = f"{base}/{endpoint}"
        
        data = data or {}
        json_data = json_data or {}
        headers = headers or {}
        try:
            response = self.session.patch(url, data=data, json=json_data, headers=headers)
            self.logger.info(f"PATCH {url} - Status: {response.status_code}")
            return response
        except Exception as e:
            self.logger.error(f"PATCH request failed for {url}: {str(e)}")
            raise
    
    def login(self, username: str, password: str) -> Dict[str, Any]:
        """Login and get authentication token"""
        login_data = {
            'username': username,
            'password': password
        }
        
        response = self.post(API_ENDPOINTS['login'], json_data=login_data)
        
        if response.status_code == 200:
            token_data = response.json()
            if 'token' in token_data:
                self.set_auth_token(token_data['token'])
            return token_data
        else:
            raise Exception(f"Login failed with status {response.status_code}: {response.text}")
    
    def logout(self) -> bool:
        """Logout user"""
        response = self.post(API_ENDPOINTS['logout'])
        return response.status_code == 200
    
    def get_user_profile(self, user_id: Optional[str] = None) -> Dict[str, Any]:
        """Get user profile information"""
        endpoint = f"{API_ENDPOINTS['users']}/{user_id}" if user_id else API_ENDPOINTS['users']
        response = self.get(endpoint)
        
        if response.status_code == 200:
            return response.json()
        else:
            raise Exception(f"Failed to get user profile: {response.status_code}")
    
    def update_user_profile(self, user_data: Dict[str, Any], user_id: Optional[str] = None) -> Dict[str, Any]:
        """Update user profile"""
        endpoint = f"{API_ENDPOINTS['users']}/{user_id}" if user_id else API_ENDPOINTS['users']
        response = self.put(endpoint, json_data=user_data)
        
        if response.status_code == 200:
            return response.json()
        else:
            raise Exception(f"Failed to update user profile: {response.status_code}")
    
    def get_assets(self, params: Optional[Dict[str, Any]] = None) -> List[Dict[str, Any]]:
        """Get assets list"""
        response = self.get(API_ENDPOINTS['assets'], params=params)
        
        if response.status_code == 200:
            return response.json()
        else:
            raise Exception(f"Failed to get assets: {response.status_code}")
    
    def get_asset_details(self, asset_id: str) -> Dict[str, Any]:
        """Get specific asset details"""
        endpoint = f"{API_ENDPOINTS['assets']}/{asset_id}"
        response = self.get(endpoint)
        
        if response.status_code == 200:
            return response.json()
        else:
            raise Exception(f"Failed to get asset details: {response.status_code}")
    
    def create_order(self, order_data: Dict[str, Any]) -> Dict[str, Any]:
        """Create new order"""
        response = self.post(API_ENDPOINTS['orders'], json_data=order_data)
        
        if response.status_code in [200, 201]:
            return response.json()
        else:
            raise Exception(f"Failed to create order: {response.status_code}")
    
    def get_orders(self, params: Optional[Dict[str, Any]] = None) -> List[Dict[str, Any]]:
        """Get orders list"""
        response = self.get(API_ENDPOINTS['orders'], params=params)
        
        if response.status_code == 200:
            return response.json()
        else:
            raise Exception(f"Failed to get orders: {response.status_code}")
    
    def get_portfolio(self, user_id: Optional[str] = None) -> Dict[str, Any]:
        """Get user portfolio"""
        endpoint = f"{API_ENDPOINTS['portfolio']}/{user_id}" if user_id else API_ENDPOINTS['portfolio']
        response = self.get(endpoint)
        
        if response.status_code == 200:
            return response.json()
        else:
            raise Exception(f"Failed to get portfolio: {response.status_code}")
    
    def upload_kyc_document(self, document_data: Dict[str, Any], files: Optional[Dict[str, str]] = None) -> Dict[str, Any]:
        """Upload KYC document"""
        headers = {'Content-Type': 'multipart/form-data'}
        response = self.post(API_ENDPOINTS['kyc'], data=document_data, headers=headers)
        
        if response.status_code in [200, 201]:
            return response.json()
        else:
            raise Exception(f"Failed to upload KYC document: {response.status_code}")
    
    def get_kyc_status(self, user_id: Optional[str] = None) -> Dict[str, Any]:
        """Get KYC status"""
        endpoint = f"{API_ENDPOINTS['kyc']}/status/{user_id}" if user_id else f"{API_ENDPOINTS['kyc']}/status"
        response = self.get(endpoint)
        
        if response.status_code == 200:
            return response.json()
        else:
            raise Exception(f"Failed to get KYC status: {response.status_code}")
    
    def validate_response_status(self, response: requests.Response, expected_status: int = 200) -> bool:
        """Validate response status code"""
        return response.status_code == expected_status
    
    def validate_response_schema(self, response: requests.Response, schema: Dict[str, Any]) -> bool:
        """Validate response against JSON schema"""
        try:
            response_data = response.json()
            # Basic schema validation - can be enhanced with jsonschema library
            for key, value_type in schema.items():
                if key not in response_data:
                    return False
                if not isinstance(response_data[key], value_type):
                    return False
            return True
        except Exception:
            return False
    
    def get_response_json(self, response: requests.Response) -> Dict[str, Any]:
        """Get JSON response data"""
        try:
            return response.json()
        except json.JSONDecodeError as e:
            self.logger.error(f"Failed to parse JSON response: {str(e)}")
            raise
    
    def get_response_text(self, response: requests.Response) -> str:
        """Get response text"""
        return response.text
    
    def get_response_headers(self, response: requests.Response) -> Dict[str, str]:
        """Get response headers"""
        return dict(response.headers)
    
    def get_response_cookies(self, response: requests.Response) -> Dict[str, str]:
        """Get response cookies"""
        return dict(response.cookies)
    
    def set_timeout(self, timeout: int) -> None:
        """Set request timeout"""
        # Note: requests.Session doesn't have a timeout attribute
        # Timeout should be set per request or use a custom session
        pass
    
    def set_proxy(self, proxy: str) -> None:
        """Set proxy for requests"""
        self.session.proxies.update({'http': proxy, 'https': proxy})
    
    def clear_session(self) -> None:
        """Clear session data"""
        self.session.cookies.clear()
        self.session.headers.clear()
    
    def close_session(self) -> None:
        """Close session"""
        self.session.close()

    def login_stepwise(self, email: str, password: str, pin: str) -> dict:
        """
        Perform the full stepwise login flow:
        1. Submit email to /auth/login
        2. Submit password to /auth/login
        3. Submit 2FA PIN to /auth/verify-2fa
        Returns the final auth token and user info.
        """
        # Ensure proper URL construction
        base = self.base_url.rstrip('/')
        
        # Step 1: Email
        email_payload = {"email": email}
        email_resp = self.session.post(f"{base}/api/v1/auth/login", json=email_payload)
        email_resp.raise_for_status()
        
        # Step 2: Password
        password_payload = {"email": email, "password": password}
        password_resp = self.session.post(f"{base}/api/v1/auth/login", json=password_payload)
        password_resp.raise_for_status()
        
        password_data = password_resp.json()
        temp_token = password_data.get("tempToken")
        if not temp_token:
            raise Exception(f"No tempToken in password response: {password_resp.text}")
        
        # Step 3: 2FA
        pin_payload = {"pin": pin}
        headers = {"Authorization": f"Bearer {temp_token}"}
        pin_resp = self.session.post(f"{base}/api/v1/auth/verify-2fa", json=pin_payload, headers=headers)
        pin_resp.raise_for_status()
        
        pin_data = pin_resp.json()
        final_token = pin_data.get("token") or pin_data.get("access_token")
        if not final_token:
            raise Exception(f"No final token in 2FA response: {pin_resp.text}")
        
        # Set the final token for subsequent requests
        self.set_auth_token(final_token)
        
        # Return final token and user info
        return {
            "token": final_token,
            "user": pin_data.get("user", {}),
            "cookies": self.session.cookies.get_dict()
        }

    def get_profile(self, token: str) -> dict:
        """
        Get the user profile using the /partners/users/me endpoint.
        Requires Bearer token.
        """
        headers = {"Authorization": f"Bearer {token}"}
        resp = self.session.get(f"{self.base_url}/api/v1/partners/users/me", headers=headers)
        resp.raise_for_status()
        return resp.json()


class APITestHelper:
    """Helper class for API testing scenarios"""
    
    def __init__(self, api_utils: APIUtils):
        self.api = api_utils
    
    def setup_test_user(self, user_data: Dict[str, Any]) -> str:
        """Setup test user and return user ID"""
        try:
            # Create test user
            response = self.api.post(API_ENDPOINTS['users'], json_data=user_data)
            if response.status_code == 201:
                user_info = response.json()
                return user_info.get('id')
            else:
                raise Exception(f"Failed to create test user: {response.status_code}")
        except Exception as e:
            self.api.logger.error(f"Failed to setup test user: {str(e)}")
            raise
    
    def cleanup_test_user(self, user_id: str) -> bool:
        """Cleanup test user"""
        try:
            response = self.api.delete(f"{API_ENDPOINTS['users']}/{user_id}")
            return response.status_code == 204
        except Exception as e:
            self.api.logger.error(f"Failed to cleanup test user: {str(e)}")
            return False
    
    def create_test_order(self, order_data: Dict[str, Any]) -> Optional[str]:
        """Create test order and return order ID"""
        try:
            response = self.api.create_order(order_data)
            return response.get('id')
        except Exception as e:
            self.api.logger.error(f"Failed to create test order: {str(e)}")
            raise
    
    def cleanup_test_order(self, order_id: str) -> bool:
        """Cleanup test order"""
        try:
            response = self.api.delete(f"{API_ENDPOINTS['orders']}/{order_id}")
            return response.status_code == 204
        except Exception as e:
            self.api.logger.error(f"Failed to cleanup test order: {str(e)}")
            return False 