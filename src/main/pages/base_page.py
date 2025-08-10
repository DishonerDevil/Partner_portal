"""
Base Page Object Model for Partner Portal
"""
import time
import logging
from typing import Optional, List, Dict, Any
from pathlib import Path
from playwright.sync_api import Page, Locator, expect
from ..constants.constants import TIMEOUTS, SCREENSHOTS_PATH
import allure


class BasePage:
    """Base page class with common reusable methods"""
    
    def __init__(self, page: Page):
        self.page = page
        self.logger = logging.getLogger(self.__class__.__name__)
        self.timeout = TIMEOUTS['long']
        
    # ==================== COMMON ACTIONS ====================
    
    @allure.step("Click element: {selector}")
    def click_element(self, selector: str, timeout: int = 30000) -> None:
        """Click on an element with explicit wait"""
        self.page.wait_for_selector(selector, timeout=timeout)
        self.page.click(selector)
    
    @allure.step("Fill text in element: {selector}")
    def fill_text(self, selector: str, text: str, timeout: int = 30000) -> None:
        """Fill text in an input field with explicit wait"""
        self.page.wait_for_selector(selector, timeout=timeout)
        self.page.fill(selector, text)
    
    @allure.step("Clear and fill text in element: {selector}")
    def clear_and_fill_text(self, selector: str, text: str, timeout: int = 30000) -> None:
        """Clear existing text and fill new text"""
        self.page.wait_for_selector(selector, timeout=timeout)
        self.page.fill(selector, "")
        self.page.fill(selector, text)
    
    @allure.step("Select option from dropdown: {selector}")
    def select_option(self, selector: str, value: str, timeout: int = 30000) -> None:
        """Select an option from dropdown"""
        self.page.wait_for_selector(selector, timeout=timeout)
        self.page.select_option(selector, value)
    
    @allure.step("Check checkbox: {selector}")
    def check_checkbox(self, selector: str, timeout: int = 30000) -> None:
        """Check a checkbox"""
        self.page.wait_for_selector(selector, timeout=timeout)
        self.page.check(selector)
    
    @allure.step("Uncheck checkbox: {selector}")
    def uncheck_checkbox(self, selector: str, timeout: int = 30000) -> None:
        """Uncheck a checkbox"""
        self.page.wait_for_selector(selector, timeout=timeout)
        self.page.uncheck(selector)
    
    @allure.step("Hover over element: {selector}")
    def hover_element(self, selector: str, timeout: int = 30000) -> None:
        """Hover over an element"""
        self.page.wait_for_selector(selector, timeout=timeout)
        self.page.hover(selector)
    
    @allure.step("Right click element: {selector}")
    def right_click(self, selector: str, timeout: int = 30000) -> None:
        """Right click on element"""
        self.page.wait_for_selector(selector, timeout=timeout)
        self.page.click(selector, button="right")
    
    @allure.step("Double click element: {selector}")
    def double_click(self, selector: str, timeout: int = 30000) -> None:
        """Double click on element"""
        self.page.wait_for_selector(selector, timeout=timeout)
        self.page.dblclick(selector)
    
    # ==================== VALIDATION METHODS ====================
    
    @allure.step("Verify element is visible: {selector}")
    def verify_element_visible(self, selector: str, timeout: int = 30000) -> None:
        """Verify element is visible"""
        expect(self.page.locator(selector)).to_be_visible(timeout=timeout)
    
    @allure.step("Verify element is not visible: {selector}")
    def verify_element_not_visible(self, selector: str, timeout: int = 30000) -> None:
        """Verify element is not visible"""
        expect(self.page.locator(selector)).not_to_be_visible(timeout=timeout)
    
    @allure.step("Verify text is present: {expected_text}")
    def verify_text_present(self, selector: str, expected_text: str, timeout: int = 30000) -> None:
        """Verify text is present in element"""
        expect(self.page.locator(selector)).to_contain_text(expected_text, timeout=timeout)
    
    @allure.step("Verify text is not present: {expected_text}")
    def verify_text_not_present(self, selector: str, expected_text: str, timeout: int = 30000) -> None:
        """Verify text is not present in element"""
        expect(self.page.locator(selector)).not_to_contain_text(expected_text, timeout=timeout)
    
    @allure.step("Verify element text equals: {expected_text}")
    def verify_element_text(self, selector: str, expected_text: str, timeout: int = 30000) -> None:
        """Verify element text equals expected text"""
        expect(self.page.locator(selector)).to_have_text(expected_text, timeout=timeout)
    
    @allure.step("Verify URL contains: {expected_url}")
    def verify_url_contains(self, expected_url: str, timeout: int = 30000) -> None:
        """Verify current URL contains expected URL"""
        expect(self.page).to_have_url(expected_url, timeout=timeout)
    
    @allure.step("Verify URL equals: {expected_url}")
    def verify_url_equals(self, expected_url: str, timeout: int = 30000) -> None:
        """Verify current URL equals expected URL"""
        expect(self.page).to_have_url(expected_url, timeout=timeout)
    
    @allure.step("Verify page title contains: {expected_title}")
    def verify_title_contains(self, expected_title: str, timeout: int = 30000) -> None:
        """Verify page title contains expected text"""
        expect(self.page).to_have_title(expected_title, timeout=timeout)
    
    @allure.step("Verify element is enabled: {selector}")
    def verify_element_enabled(self, selector: str, timeout: int = 30000) -> None:
        """Verify element is enabled"""
        expect(self.page.locator(selector)).to_be_enabled(timeout=timeout)
    
    @allure.step("Verify element is disabled: {selector}")
    def verify_element_disabled(self, selector: str, timeout: int = 30000) -> None:
        """Verify element is disabled"""
        expect(self.page.locator(selector)).to_be_disabled(timeout=timeout)
    
    @allure.step("Verify element count: {selector}")
    def verify_element_count(self, selector: str, expected_count: int, timeout: int = 30000) -> None:
        """Verify number of elements matching selector"""
        expect(self.page.locator(selector)).to_have_count(expected_count, timeout=timeout)
    
    # ==================== UTILITY METHODS ====================
    
    @allure.step("Wait for page load")
    def wait_for_page_load(self) -> None:
        """Wait for page to load completely"""
        self.page.wait_for_load_state("networkidle")
    
    @allure.step("Wait for element: {selector}")
    def wait_for_element(self, selector: str, timeout: int = 30000) -> None:
        """Wait for element to be present"""
        self.page.wait_for_selector(selector, timeout=timeout)
    
    @allure.step("Wait for element hidden: {selector}")
    def wait_for_element_hidden(self, selector: str, timeout: int = 30000) -> None:
        """Wait for element to be hidden"""
        self.page.wait_for_selector(selector, state="hidden", timeout=timeout)
    
    @allure.step("Get element text: {selector}")
    def get_element_text(self, selector: str, timeout: int = 30000) -> str:
        """Get text from element"""
        self.page.wait_for_selector(selector, timeout=timeout)
        text = self.page.locator(selector).text_content()
        return text or ""
    
    @allure.step("Get element attribute: {selector}")
    def get_element_attribute(self, selector: str, attribute: str, timeout: int = 30000) -> Optional[str]:
        """Get attribute value from element"""
        self.page.wait_for_selector(selector, timeout=timeout)
        return self.page.locator(selector).get_attribute(attribute)
    
    @allure.step("Take screenshot: {name}")
    def take_screenshot(self, name: str = "screenshot") -> str:
        """Take screenshot and return path"""
        timestamp = int(time.time())
        screenshot_path = f"screenshots/{name}_{timestamp}.png"
        Path("screenshots").mkdir(exist_ok=True)
        self.page.screenshot(path=screenshot_path)
        allure.attach.file(screenshot_path, name=name, attachment_type=allure.attachment_type.PNG)
        return screenshot_path
    
    @allure.step("Scroll to element: {selector}")
    def scroll_to_element(self, selector: str, timeout: int = 30000) -> None:
        """Scroll to element"""
        self.page.wait_for_selector(selector, timeout=timeout)
        self.page.locator(selector).scroll_into_view_if_needed()
    
    @allure.step("Press key: {key}")
    def press_key(self, key: str) -> None:
        """Press a key"""
        self.page.keyboard.press(key)
    
    @allure.step("Type text: {text}")
    def type_text(self, text: str) -> None:
        """Type text using keyboard"""
        self.page.keyboard.type(text)
    
    # ==================== NAVIGATION METHODS ====================
    
    @allure.step("Navigate to URL: {url}")
    def navigate_to(self, url: str) -> None:
        """Navigate to URL"""
        self.page.goto(url)
        self.wait_for_page_load()
    
    @allure.step("Go back")
    def go_back(self) -> None:
        """Go back to previous page"""
        self.page.go_back()
        self.wait_for_page_load()
    
    @allure.step("Go forward")
    def go_forward(self) -> None:
        """Go forward to next page"""
        self.page.go_forward()
        self.wait_for_page_load()
    
    @allure.step("Refresh page")
    def refresh_page(self) -> None:
        """Refresh current page"""
        self.page.reload()
        self.wait_for_page_load()
    
    @allure.step("Wait for URL: {url}")
    def wait_for_url(self, url: str, timeout: int = 30000) -> None:
        """Wait for URL to match"""
        self.page.wait_for_url(url, timeout=timeout)
    
    @allure.step("Get current URL")
    def get_current_url(self) -> str:
        """Get current page URL"""
        return self.page.url
    
    @allure.step("Get page title")
    def get_page_title(self) -> str:
        """Get page title"""
        return self.page.title()
    
    # ==================== ALERT METHODS ====================
    
    @allure.step("Accept alert")
    def accept_alert(self) -> None:
        """Accept alert dialog"""
        self.page.on("dialog", lambda dialog: dialog.accept())
    
    @allure.step("Dismiss alert")
    def dismiss_alert(self) -> None:
        """Dismiss alert dialog"""
        self.page.on("dialog", lambda dialog: dialog.dismiss())
    
    @allure.step("Get alert text")
    def get_alert_text(self) -> str:
        """Get alert dialog text"""
        alert_text = []
        self.page.on("dialog", lambda dialog: alert_text.append(dialog.message))
        return alert_text[0] if alert_text else ""
    
    # ==================== FRAME METHODS ====================
    
    @allure.step("Switch to frame: {selector}")
    def switch_to_frame(self, selector: str) -> None:
        """Switch to iframe"""
        self.page.frame_locator(selector)
    
    @allure.step("Switch to default content")
    def switch_to_default_content(self) -> None:
        """Switch back to default content"""
        self.page.frame_locator("html")
    
    # ==================== WINDOW METHODS ====================
    
    @allure.step("Switch to new window")
    def switch_to_new_window(self) -> None:
        """Switch to newly opened window"""
        self.page.wait_for_event("popup")
        new_page = self.page.context.pages[-1]
        self.page = new_page
    
    @allure.step("Close current window")
    def close_current_window(self) -> None:
        """Close current window"""
        self.page.close()
    
    # ==================== COOKIE METHODS ====================
    
    @allure.step("Add cookie: {name}")
    def add_cookie(self, name: str, value: str, domain: str | None = None) -> None:
        """Add cookie"""
        cookie_data = {"name": name, "value": value}
        if domain:
            cookie_data["domain"] = domain
        self.page.context.add_cookies([cookie_data])  # type: ignore
    
    @allure.step("Delete cookie: {name}")
    def delete_cookie(self, name: str) -> None:
        """Delete cookie"""
        self.page.context.clear_cookies()
    
    @allure.step("Get all cookies")
    def get_all_cookies(self) -> List:
        """Get all cookies"""
        return self.page.context.cookies()
    
    # ==================== FILE UPLOAD METHODS ====================
    
    @allure.step("Upload file: {file_path}")
    def upload_file(self, selector: str, file_path: str, timeout: int = 30000) -> None:
        """Upload file using file input"""
        self.page.wait_for_selector(selector, timeout=timeout)
        self.page.set_input_files(selector, file_path)
    
    # ==================== DRAG AND DROP METHODS ====================
    
    @allure.step("Drag and drop: {source} to {target}")
    def drag_and_drop(self, source_selector: str, target_selector: str, timeout: int = 30000) -> None:
        """Drag and drop element"""
        self.page.wait_for_selector(source_selector, timeout=timeout)
        self.page.wait_for_selector(target_selector, timeout=timeout)
        self.page.locator(source_selector).drag_to(self.page.locator(target_selector))
    
    # ==================== ELEMENT STATE METHODS ====================
    
    @allure.step("Check if element is visible: {selector}")
    def is_element_visible(self, selector: str, timeout: int = 30000) -> bool:
        """Check if element is visible"""
        try:
            self.page.wait_for_selector(selector, timeout=timeout)
            return self.page.locator(selector).is_visible()
        except:
            return False
    
    @allure.step("Check if element is enabled: {selector}")
    def is_element_enabled(self, selector: str, timeout: int = 30000) -> bool:
        """Check if element is enabled"""
        try:
            self.page.wait_for_selector(selector, timeout=timeout)
            return self.page.locator(selector).is_enabled()
        except:
            return False
    
    @allure.step("Check if checkbox is checked: {selector}")
    def is_checkbox_checked(self, selector: str, timeout: int = 30000) -> bool:
        """Check if checkbox is checked"""
        try:
            self.page.wait_for_selector(selector, timeout=timeout)
            return self.page.locator(selector).is_checked()
        except:
            return False
    
    # ==================== LEGACY METHODS (for backward compatibility) ====================
    
    def get_element(self, selector: str, timeout: Optional[int] = None) -> Locator:
        """Get element locator (legacy method)"""
        timeout = timeout or self.timeout
        self.page.wait_for_selector(selector, timeout=timeout)
        return self.page.locator(selector)
    
    def get_elements(self, selector: str) -> List[Locator]:
        """Get all elements matching selector (legacy method)"""
        return self.page.locator(selector).all()
    
    def click(self, selector: str, timeout: Optional[int] = None) -> None:
        """Click element (legacy method)"""
        self.click_element(selector, timeout or self.timeout)
    
    def type_text_legacy(self, selector: str, text: str, timeout: Optional[int] = None) -> None:
        """Type text in element (legacy method)"""
        self.fill_text(selector, text, timeout or self.timeout)
    
    def get_text(self, selector: str, timeout: Optional[int] = None) -> str:
        """Get text from element (legacy method)"""
        return self.get_element_text(selector, timeout or self.timeout)
    
    def get_attribute(self, selector: str, attribute: str, timeout: Optional[int] = None) -> str:
        """Get attribute from element (legacy method)"""
        attr_value = self.get_element_attribute(selector, attribute, timeout or self.timeout)
        return attr_value or "" 