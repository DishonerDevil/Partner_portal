"""
Environment Configuration for Partner Portal Automation
"""
import os
from typing import Dict, Any
from dataclasses import dataclass


@dataclass
class EnvironmentConfig:
    """Environment configuration data class"""
    name: str
    base_url: str
    api_base_url: str
    admin_email: str
    admin_password: str
    test_user_email: str
    test_user_password: str
    test_user_pin: str
    timeout: int
    headless: bool
    browser_type: str
    screenshot_dir: str
    report_dir: str
    log_level: str


class EnvironmentManager:
    """Manages environment-specific configurations"""
    
    # Environment configurations
    ENVIRONMENTS = {
        "qa": EnvironmentConfig(
            name="QA",
            base_url="https://partner-qa1.gripinvest.in",
            api_base_url="https://partner-qa1.gripinvest.in/api",
            admin_email="admin@qa.gripinvest.in",
            admin_password="Admin@123",
            test_user_email="uditnegi27@gmail.com",
            test_user_password="Udit@@12",
            test_user_pin="828781",
            timeout=30,
            headless=True,
            browser_type="chromium",
            screenshot_dir="reports/screenshots/qa",
            report_dir="reports/qa",
            log_level="INFO"
        ),
        "staging": EnvironmentConfig(
            name="Staging",
            base_url="https://partner-staging.gripinvest.in",
            api_base_url="https://partner-staging.gripinvest.in/api",
            admin_email="admin@staging.gripinvest.in",
            admin_password="Admin@123",
            test_user_email="test@staging.gripinvest.in",
            test_user_password="Test@123",
            test_user_pin="123456",
            timeout=30,
            headless=True,
            browser_type="chromium",
            screenshot_dir="reports/screenshots/staging",
            report_dir="reports/staging",
            log_level="INFO"
        ),
        "dev": EnvironmentConfig(
            name="Development",
            base_url="https://partner-dev.gripinvest.in",
            api_base_url="https://partner-dev.gripinvest.in/api",
            admin_email="admin@dev.gripinvest.in",
            admin_password="Admin@123",
            test_user_email="test@dev.gripinvest.in",
            test_user_password="Test@123",
            test_user_pin="123456",
            timeout=30,
            headless=False,  # Show browser for debugging
            browser_type="chromium",
            screenshot_dir="reports/screenshots/dev",
            report_dir="reports/dev",
            log_level="DEBUG"
        ),
        "prod": EnvironmentConfig(
            name="Production",
            base_url="https://partner.gripinvest.in",
            api_base_url="https://partner.gripinvest.in/api",
            admin_email="admin@prod.gripinvest.in",
            admin_password="Admin@123",
            test_user_email="test@prod.gripinvest.in",
            test_user_password="Test@123",
            test_user_pin="123456",
            timeout=60,  # Longer timeout for production
            headless=True,
            browser_type="chromium",
            screenshot_dir="reports/screenshots/prod",
            report_dir="reports/prod",
            log_level="WARNING"
        )
    }
    
    def __init__(self, environment: str | None = None):
        """
        Initialize environment manager
        
        Args:
            environment (str | None): Environment name (qa, staging, dev, prod)
        """
        self.environment = environment or self._get_default_environment()
        self.config = self._get_environment_config()
        self._setup_environment()
    
    def _get_default_environment(self) -> str:
        """Get default environment from environment variable or default to qa"""
        return os.getenv('TEST_ENV', 'qa').lower()
    
    def _get_environment_config(self) -> EnvironmentConfig:
        """Get configuration for the specified environment"""
        if self.environment not in self.ENVIRONMENTS:
            raise ValueError(f"Unknown environment: {self.environment}. "
                           f"Available environments: {list(self.ENVIRONMENTS.keys())}")
        
        return self.ENVIRONMENTS[self.environment]
    
    def _setup_environment(self):
        """Setup environment-specific configurations"""
        # Set environment variables
        os.environ['TEST_ENV'] = self.environment
        os.environ['BASE_URL'] = self.config.base_url
        os.environ['API_BASE_URL'] = self.config.api_base_url
        os.environ['BROWSER_TYPE'] = self.config.browser_type
        os.environ['HEADLESS'] = str(self.config.headless).lower()
        os.environ['TIMEOUT'] = str(self.config.timeout)
        
        # Create directories
        self._create_directories()
    
    def _create_directories(self):
        """Create environment-specific directories"""
        import os
        from pathlib import Path
        
        directories = [
            self.config.screenshot_dir,
            self.config.report_dir,
            f"{self.config.report_dir}/allure-results",
            f"{self.config.report_dir}/allure-report"
        ]
        
        for directory in directories:
            Path(directory).mkdir(parents=True, exist_ok=True)
    
    def get_config(self) -> EnvironmentConfig:
        """Get current environment configuration"""
        return self.config
    
    def get_base_url(self) -> str:
        """Get base URL for current environment"""
        return self.config.base_url
    
    def get_api_base_url(self) -> str:
        """Get API base URL for current environment"""
        return self.config.api_base_url
    
    def get_test_credentials(self) -> Dict[str, str]:
        """Get test user credentials for current environment"""
        return {
            "email": self.config.test_user_email,
            "password": self.config.test_user_password,
            "pin": self.config.test_user_pin
        }
    
    def get_admin_credentials(self) -> Dict[str, str]:
        """Get admin credentials for current environment"""
        return {
            "email": self.config.admin_email,
            "password": self.config.admin_password
        }
    
    def get_browser_config(self) -> Dict[str, Any]:
        """Get browser configuration for current environment"""
        return {
            "browser_type": self.config.browser_type,
            "headless": self.config.headless,
            "timeout": self.config.timeout
        }
    
    def get_report_config(self) -> Dict[str, str]:
        """Get reporting configuration for current environment"""
        return {
            "screenshot_dir": self.config.screenshot_dir,
            "report_dir": self.config.report_dir
        }
    
    def switch_environment(self, environment: str):
        """Switch to a different environment"""
        if environment not in self.ENVIRONMENTS:
            raise ValueError(f"Unknown environment: {environment}")
        
        self.environment = environment
        self.config = self._get_environment_config()
        self._setup_environment()
    
    def list_environments(self) -> Dict[str, str]:
        """List all available environments"""
        return {env: config.name for env, config in self.ENVIRONMENTS.items()}
    
    def validate_environment(self) -> bool:
        """Validate current environment configuration"""
        try:
            import requests
            response = requests.get(f"{self.config.base_url}/health", timeout=10)
            return response.status_code == 200
        except Exception:
            return False


# Global environment manager instance
env_manager = EnvironmentManager()


def get_current_environment() -> str:
    """Get current environment name"""
    return env_manager.environment


def get_base_url() -> str:
    """Get base URL for current environment"""
    return env_manager.get_base_url()


def get_api_base_url() -> str:
    """Get API base URL for current environment"""
    return env_manager.get_api_base_url()


def get_test_credentials() -> Dict[str, str]:
    """Get test user credentials for current environment"""
    return env_manager.get_test_credentials()


def get_admin_credentials() -> Dict[str, str]:
    """Get admin credentials for current environment"""
    return env_manager.get_admin_credentials()


def get_browser_config() -> Dict[str, Any]:
    """Get browser configuration for current environment"""
    return env_manager.get_browser_config()


def get_report_config() -> Dict[str, str]:
    """Get reporting configuration for current environment"""
    return env_manager.get_report_config()


def switch_environment(environment: str):
    """Switch to a different environment"""
    env_manager.switch_environment(environment)


def list_environments() -> Dict[str, str]:
    """List all available environments"""
    return env_manager.list_environments()


def validate_environment() -> bool:
    """Validate current environment configuration"""
    return env_manager.validate_environment() 