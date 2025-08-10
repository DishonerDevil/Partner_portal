import pytest
from playwright.sync_api import Page, expect


class TestBasic:
    """Basic test cases to verify framework setup"""
    
    @pytest.mark.ui
    def test_page_loads(self, page: Page):
        """Test that a page can be loaded"""
        page.goto("https://example.com")
        expect(page).to_have_title("Example Domain")
    
    @pytest.mark.ui
    def test_element_visibility(self, page: Page):
        """Test element visibility"""
        page.goto("https://example.com")
        expect(page.locator("h1")).to_be_visible()
        expect(page.locator("h1")).to_contain_text("Example Domain")
    
    @pytest.mark.api
    def test_api_health(self):
        """Test API health check"""
        import requests
        
        response = requests.get("https://httpbin.org/status/200")
        assert response.status_code == 200
    
    def test_framework_setup(self):
        """Test that the framework is properly set up"""
        assert True  # This test should always pass 