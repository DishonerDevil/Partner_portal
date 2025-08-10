"""
API Configuration Management

This module provides centralized configuration management for API testing including:
- Environment-specific API endpoints and settings
- Authentication configuration
- Request/response timeout settings
- Retry and error handling configuration
- Performance and load testing settings
- API version management

Author: QA Automation Team
Date: 2024
"""

import os
import json
from typing import Dict, Any, Optional
from pathlib import Path
import logging

logger = logging.getLogger(__name__)


class APIConfig:
    """
    Centralized API configuration management class.
    
    This class provides configuration management for all API testing operations
    including environment-specific settings, authentication, timeouts, and
    performance parameters.
    
    Features:
    - Environment-specific configuration
    - Dynamic configuration loading
    - Default value management
    - Configuration validation
    - Environment variable overrides
    
    Example Usage:
        config = APIConfig('qa')
        base_url = config.get_base_url()
        timeout = config.get_timeout()
        headers = config.get_default_headers()
    """
    
    def __init__(self, environment: Optional[str] = None):
        """
        Initialize API configuration for specified environment.
        
        Args:
            environment (str, optional): Environment name (qa, staging, prod)
                                       If not provided, uses ENV environment variable
        """
        self.environment = environment or os.getenv('ENV', 'qa')
        self.config_data = self._load_configuration()
        logger.info(f"Initialized API configuration for environment: {self.environment}")
    
    def _load_configuration(self) -> Dict[str, Any]:
        """
        Load configuration data from config files and environment variables.
        
        Returns:
            Dict[str, Any]: Configuration data for the current environment
        """
        # Default configuration
        default_config = {
            'timeout': 30,
            'max_retries': 3,
            'retry_delay': 1,
            'default_headers': {
                'Content-Type': 'application/json',
                'Accept': 'application/json',
                'User-Agent': 'PartnerPortal-API-Test/1.0'
            },
            'auth': {
                'token_type': 'Bearer',
                'token_header': 'Authorization'
            },
            'performance': {
                'concurrent_requests': 10,
                'rate_limit_delay': 0.1
            }
        }
        
        # Environment-specific configuration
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
        
        # Load environment-specific config
        env_config = env_configs.get(self.environment, env_configs['qa'])
        
        # Merge configurations
        config = {**default_config, **env_config}
        
        # Override with environment variables
        config = self._apply_environment_overrides(config)
        
        return config
    
    def _apply_environment_overrides(self, config: Dict[str, Any]) -> Dict[str, Any]:
        """
        Apply environment variable overrides to configuration.
        
        Args:
            config (Dict[str, Any]): Base configuration
            
        Returns:
            Dict[str, Any]: Configuration with environment variable overrides
        """
        # API Base URL override
        if os.getenv('API_BASE_URL'):
            config['base_url'] = os.getenv('API_BASE_URL')
        
        # Timeout override
        api_timeout = os.getenv('API_TIMEOUT')
        if api_timeout:
            config['timeout'] = int(api_timeout)
        
        # Retry configuration override
        api_max_retries = os.getenv('API_MAX_RETRIES')
        if api_max_retries:
            config['max_retries'] = int(api_max_retries)
        
        api_retry_delay = os.getenv('API_RETRY_DELAY')
        if api_retry_delay:
            config['retry_delay'] = float(api_retry_delay)
        
        # Performance configuration override
        api_concurrent_requests = os.getenv('API_CONCURRENT_REQUESTS')
        if api_concurrent_requests:
            config['performance']['concurrent_requests'] = int(api_concurrent_requests)
        
        return config
    
    # ==================== CONFIGURATION GETTERS ====================
    
    def get_base_url(self) -> str:
        """
        Get API base URL for current environment.
        
        Returns:
            str: Base URL for API endpoints
        """
        return self.config_data['base_url']
    
    def get_api_version(self) -> str:
        """
        Get API version for current environment.
        
        Returns:
            str: API version string
        """
        return self.config_data['api_version']
    
    def get_timeout(self) -> int:
        """
        Get request timeout in seconds.
        
        Returns:
            int: Request timeout in seconds
        """
        return self.config_data['timeout']
    
    def get_max_retries(self) -> int:
        """
        Get maximum number of retry attempts.
        
        Returns:
            int: Maximum retry attempts
        """
        return self.config_data['max_retries']
    
    def get_retry_delay(self) -> float:
        """
        Get delay between retry attempts in seconds.
        
        Returns:
            float: Retry delay in seconds
        """
        return self.config_data['retry_delay']
    
    def get_default_headers(self) -> Dict[str, str]:
        """
        Get default headers for API requests.
        
        Returns:
            Dict[str, str]: Default request headers
        """
        return self.config_data['default_headers'].copy()
    
    def get_auth_config(self) -> Dict[str, str]:
        """
        Get authentication configuration.
        
        Returns:
            Dict[str, str]: Authentication configuration
        """
        return self.config_data['auth'].copy()
    
    def get_performance_config(self) -> Dict[str, Any]:
        """
        Get performance testing configuration.
        
        Returns:
            Dict[str, Any]: Performance configuration
        """
        return self.config_data['performance'].copy()
    
    # ==================== ENDPOINT BUILDERS ====================
    
    def build_endpoint(self, path: str) -> str:
        """
        Build full API endpoint URL.
        
        Args:
            path (str): API endpoint path (e.g., '/auth/login')
            
        Returns:
            str: Full API endpoint URL
        """
        base_url = self.get_base_url().rstrip('/')
        api_version = self.get_api_version()
        
        # Build endpoint with version
        if path.startswith('/'):
            path = path[1:]
        
        return f"{base_url}/api/{api_version}/{path}"
    
    def build_auth_endpoint(self, path: str) -> str:
        """
        Build authentication API endpoint URL.
        
        Args:
            path (str): Authentication endpoint path (e.g., 'login')
            
        Returns:
            str: Full authentication endpoint URL
        """
        return self.build_endpoint(f"auth/{path}")
    
    def build_user_endpoint(self, path: str) -> str:
        """
        Build user management API endpoint URL.
        
        Args:
            path (str): User endpoint path (e.g., 'profile')
            
        Returns:
            str: Full user endpoint URL
        """
        return self.build_endpoint(f"users/{path}")
    
    def build_investment_endpoint(self, path: str) -> str:
        """
        Build investment API endpoint URL.
        
        Args:
            path (str): Investment endpoint path (e.g., 'portfolio')
            
        Returns:
            str: Full investment endpoint URL
        """
        return self.build_endpoint(f"investments/{path}")
    
    # ==================== CONFIGURATION VALIDATION ====================
    
    def validate_configuration(self) -> bool:
        """
        Validate current configuration settings.
        
        Returns:
            bool: True if configuration is valid, False otherwise
        """
        try:
            # Check required fields
            required_fields = ['base_url', 'timeout', 'max_retries']
            for field in required_fields:
                if field not in self.config_data:
                    logger.error(f"Missing required configuration field: {field}")
                    return False
            
            # Validate URL format
            base_url = self.config_data['base_url']
            if not base_url.startswith(('http://', 'https://')):
                logger.error(f"Invalid base URL format: {base_url}")
                return False
            
            # Validate numeric fields
            if not isinstance(self.config_data['timeout'], (int, float)) or self.config_data['timeout'] <= 0:
                logger.error(f"Invalid timeout value: {self.config_data['timeout']}")
                return False
            
            if not isinstance(self.config_data['max_retries'], int) or self.config_data['max_retries'] < 0:
                logger.error(f"Invalid max_retries value: {self.config_data['max_retries']}")
                return False
            
            logger.info("Configuration validation passed")
            return True
            
        except Exception as e:
            logger.error(f"Configuration validation failed: {str(e)}")
            return False
    
    # ==================== CONFIGURATION EXPORT ====================
    
    def export_configuration(self, file_path: Optional[str] = None) -> str:
        """
        Export current configuration to JSON file.
        
        Args:
            file_path (str, optional): Output file path
                                      If not provided, uses default location
            
        Returns:
            str: Path to exported configuration file
        """
        if not file_path:
            file_path = f"api_config_{self.environment}.json"
        
        try:
            with open(file_path, 'w') as f:
                json.dump(self.config_data, f, indent=2)
            
            logger.info(f"Configuration exported to: {file_path}")
            return file_path
            
        except Exception as e:
            logger.error(f"Failed to export configuration: {str(e)}")
            raise
    
    def get_configuration_summary(self) -> Dict[str, Any]:
        """
        Get configuration summary for reporting.
        
        Returns:
            Dict[str, Any]: Configuration summary
        """
        return {
            'environment': self.environment,
            'base_url': self.get_base_url(),
            'api_version': self.get_api_version(),
            'timeout': self.get_timeout(),
            'max_retries': self.get_max_retries(),
            'retry_delay': self.get_retry_delay(),
            'concurrent_requests': self.get_performance_config().get('concurrent_requests', 10)
        }


# Global configuration instance
api_config = APIConfig() 