"""
Browser Configuration for Playwright Framework
"""
import os
from typing import Dict, Any
from playwright.sync_api import sync_playwright, Browser, BrowserContext, Page


class BrowserConfig:
    """Browser configuration and setup for Playwright"""
    
    def __init__(self):
        self.browser_type = os.getenv('BROWSER_TYPE', 'chromium')
        self.headless = os.getenv('HEADLESS', 'true').lower() == 'true'
        self.slow_mo = int(os.getenv('SLOW_MO', '0'))
        self.viewport_width = int(os.getenv('VIEWPORT_WIDTH', '1920'))
        self.viewport_height = int(os.getenv('VIEWPORT_HEIGHT', '1080'))
        self.timeout = int(os.getenv('TIMEOUT', '30000'))
        
    def get_browser_options(self) -> Dict[str, Any]:
        """Get browser-specific options"""
        options = {
            'headless': self.headless,
            'slow_mo': self.slow_mo,
            'args': [
                '--no-sandbox',
                '--disable-dev-shm-usage',
                '--disable-web-security',
                '--disable-features=VizDisplayCompositor'
            ]
        }
        
        if self.browser_type == 'chromium':
            options.update({
                'args': options['args'] + [
                    '--disable-blink-features=AutomationControlled',
                    '--disable-extensions'
                ]
            })
        elif self.browser_type == 'firefox':
            options.update({
                'firefox_user_prefs': {
                    'dom.webdriver.enabled': False,
                    'useAutomationExtension': False
                }
            })
            
        return options
    
    def get_context_options(self) -> Dict[str, Any]:
        """Get browser context options"""
        return {
            'viewport': {
                'width': self.viewport_width,
                'height': self.viewport_height
            },
            'user_agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'ignore_https_errors': True,
            'java_script_enabled': True,
            'accept_downloads': True
        }


class BrowserManager:
    """Manages browser instances and contexts"""
    
    def __init__(self):
        self.config = BrowserConfig()
        self.playwright = None
        self.browser = None
        self.context = None
        self.page = None
        
    def start_browser(self) -> Browser:
        """Start browser instance"""
        self.playwright = sync_playwright().start()
        
        if self.config.browser_type == 'chromium':
            self.browser = self.playwright.chromium.launch(**self.config.get_browser_options())
        elif self.config.browser_type == 'firefox':
            self.browser = self.playwright.firefox.launch(**self.config.get_browser_options())
        elif self.config.browser_type == 'webkit':
            self.browser = self.playwright.webkit.launch(**self.config.get_browser_options())
        else:
            raise ValueError(f"Unsupported browser type: {self.config.browser_type}")
            
        return self.browser
    
    def create_context(self) -> BrowserContext:
        """Create browser context"""
        if not self.browser:
            self.start_browser()
            
        assert self.browser is not None  # Type assertion
        self.context = self.browser.new_context(**self.config.get_context_options())
        return self.context
    
    def create_page(self) -> Page:
        """Create new page"""
        if not self.context:
            self.create_context()
            
        assert self.context is not None  # Type assertion
        self.page = self.context.new_page()
        self.page.set_default_timeout(self.config.timeout)
        return self.page
    
    def close(self):
        """Close browser and cleanup"""
        if self.page:
            self.page.close()
        if self.context:
            self.context.close()
        if self.browser:
            self.browser.close()
        if self.playwright:
            self.playwright.stop()


# Mobile device configurations
MOBILE_DEVICES = {
    'iPhone_12': {
        'user_agent': 'Mozilla/5.0 (iPhone; CPU iPhone OS 14_4 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/14.0.3 Mobile/15E148 Safari/604.1',
        'viewport': {'width': 390, 'height': 844},
        'device_scale_factor': 3,
        'is_mobile': True,
        'has_touch': True
    },
    'Samsung_Galaxy_S20': {
        'user_agent': 'Mozilla/5.0 (Linux; Android 10; SM-G981B) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/80.0.3987.162 Mobile Safari/537.36',
        'viewport': {'width': 360, 'height': 800},
        'device_scale_factor': 3,
        'is_mobile': True,
        'has_touch': True
    },
    'iPad': {
        'user_agent': 'Mozilla/5.0 (iPad; CPU OS 14_4 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/14.0.3 Mobile/15E148 Safari/604.1',
        'viewport': {'width': 768, 'height': 1024},
        'device_scale_factor': 2,
        'is_mobile': True,
        'has_touch': True
    }
}


def get_mobile_context(browser: Browser, device_name: str = 'iPhone_12') -> BrowserContext:
    """Create mobile browser context"""
    if device_name not in MOBILE_DEVICES:
        raise ValueError(f"Unsupported device: {device_name}")
        
    device_config = MOBILE_DEVICES[device_name]
    return browser.new_context(**device_config) 