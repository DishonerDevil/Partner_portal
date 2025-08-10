import pytest
import json
import os
from playwright.sync_api import sync_playwright, Page, Browser, BrowserContext
from typing import Generator
from src.main.utils.db_utils import DatabaseConnection


@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    """Configure browser context arguments"""
    return {
        **browser_context_args,
        "viewport": {
            "width": 1920,
            "height": 1080,
        },
        "ignore_https_errors": True,
        "record_video_dir": "resources/screenshots/videos",
        "record_video_size": {
            "width": 1920,
            "height": 1080,
        }
    }


@pytest.fixture(scope="session")
def browser_type_launch_args():
    """Configure browser launch arguments"""
    return {
        "headless": False,  # Set to True for CI/CD
        "slow_mo": 1000,
        "args": [
            "--no-sandbox",
            "--disable-setuid-sandbox",
            "--disable-dev-shm-usage",
            "--disable-accelerated-2d-canvas",
            "--no-first-run",
            "--no-zygote",
            "--disable-gpu"
        ]
    }


@pytest.fixture(scope="session")
def base_url():
    """Base URL for the application"""
    return "https://partner-portal.gripinvest.com"


@pytest.fixture(scope="session")
def test_data():
    """Load test data from JSON file"""
    test_data_path = os.path.join(os.path.dirname(__file__), 'data', 'test_users.json')
    with open(test_data_path, 'r') as f:
        return json.load(f)


@pytest.fixture(scope="function")
def page(browser: Browser) -> Generator[Page, None, None]:
    """Create a new page for each test"""
    context = browser.new_context()
    page = context.new_page()
    
    # Set default timeout
    page.set_default_timeout(30000)
    
    yield page
    
    # Cleanup
    page.close()
    context.close()


@pytest.fixture(scope="function")
def authenticated_page(page: Page, test_data: dict, base_url: str) -> Generator[Page, None, None]:
    """Create an authenticated page for tests that require login"""
    from src.main.pages.login_page import LoginPage
    
    login_page = LoginPage(page)
    
    # Navigate to login page
    page.goto(f"{base_url}/login")
    
    # Perform login
    user_data = test_data['valid_user']
    login_page.complete_login_flow(user_data['email'], user_data['password'], user_data.get('pin', '123456'))
    
    # Wait for successful login
    page.wait_for_url("*/dashboard")
    
    yield page


def pytest_configure(config):
    """Configure pytest"""
    # Add custom markers
    config.addinivalue_line(
        "markers", "smoke: mark test as smoke test"
    )
    config.addinivalue_line(
        "markers", "regression: mark test as regression test"
    )
    config.addinivalue_line(
        "markers", "api: mark test as API test"
    )
    config.addinivalue_line(
        "markers", "ui: mark test as UI test"
    )


def pytest_collection_modifyitems(config, items):
    """Modify test collection"""
    for item in items:
        # Add default markers based on test file name
        if "test_login" in item.nodeid:
            item.add_marker(pytest.mark.ui)
        elif "test_api" in item.nodeid:
            item.add_marker(pytest.mark.api)


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Hook to capture screenshots on test failure"""
    outcome = yield
    rep = outcome.get_result()
    
    if rep.when == "call" and rep.failed:
        try:
            # Get the page object from the test
            page = item.funcargs.get("page")
            if page:
                # Take screenshot
                screenshot_path = f"resources/screenshots/failure_{item.name}_{call.when}.png"
                page.screenshot(path=screenshot_path)
                print(f"Screenshot saved: {screenshot_path}")
        except Exception as e:
            print(f"Failed to take screenshot: {e}") 

@pytest.fixture(scope="session")
def db_connection():
    db = DatabaseConnection()
    yield db
    db.close()