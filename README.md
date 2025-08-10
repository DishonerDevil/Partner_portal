# Partner Portal Test Automation Framework

A robust, scalable test automation framework for the Partner Portal application using **Python**, **Playwright**, **Pytest**, and **Allure Reporting**.

## 🏗️ **Project Architecture**

```
partner-portal-automtation/
├── src/
│   ├── main/
│   │   ├── pages/           # Page Object Models
│   │   │   ├── base_page.py # Enhanced base page with common methods
│   │   │   └── login_page.py # Login page object
│   │   ├── utils/           # Utility functions
│   │   ├── constants/       # Constants and configurations
│   │   └── config/          # Configuration management
│   └── test/
│       ├── features/        # Test scenarios with BDD-style names
│       ├── conftest.py      # Pytest fixtures
│       └── data/           # Test data
├── resources/
│   └── locators/           # 📍 LOCATOR REPOSITORY
│       ├── login_locators.py
│       ├── dashboard_locators.py
│       └── portfolio_locators.py
├── reports/
│   ├── allure-results/     # Allure test results
│   └── allure-report/      # Generated Allure reports
├── screenshots/            # Test screenshots
└── scripts/
    └── run_tests.py        # Enhanced test runner
```

## 🚀 **Key Features**

### ✅ **Enhanced Base Page**
- **50+ reusable methods** for common actions
- **Allure step annotations** for detailed reporting
- **Built-in error handling** and retry logic
- **Screenshot capture** on failures
- **Multiple selector strategies** support

### 📍 **Locator Repository**
- **Centralized element management**
- **Organized by page/feature**
- **Easy maintenance** and updates
- **Type-safe locator access**

### 📊 **Allure Reporting**
- **Beautiful interactive reports**
- **Test trends and history**
- **Screenshot attachments**
- **Detailed step-by-step execution**
- **Filtering and search capabilities**

### 🧪 **BDD-Style Test Names**
- **Descriptive test scenarios**
- **Professional reporting**
- **Clear test documentation**
- **Stakeholder-friendly**

## 🛠️ **Setup & Installation**

### 1. **Clone and Setup**
```bash
git clone <repository-url>
cd partner-portal-automtation
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 2. **Install Dependencies**
```bash
pip install -r requirements.txt
```

### 3. **Install Playwright Browsers**
```bash
playwright install
```

### 4. **Setup Project Structure**
```bash
python scripts/run_tests.py --setup
```

## 🎯 **Running Tests**

### **Quick Start Commands**
```bash
# Run all tests with default settings
pytest

# Run all tests with Allure reporting
pytest --alluredir=reports/allure-results

# Run specific test file
pytest src/test/features/test_login_features.py

# Run tests by marker/tag
pytest -m "smoke"
pytest -m "ui and not slow"
pytest -m "api"
```

### **Advanced Test Execution**

#### **1. Running Specific Tests**
```bash
# Run specific test method
pytest src/test/features/test_login_features.py::TestLoginFeatures::test_user_should_be_able_to_login_successfully_with_valid_credentials

# Run all tests in a directory
pytest src/test/features/

# Run tests matching a pattern
pytest -k "login"
pytest -k "test_user_should_be_able_to"
```

#### **2. Parallel Execution**
```bash
# Run tests in parallel (4 workers)
pytest -n 4

# Run tests in parallel with auto worker detection
pytest -n auto

# Run with specific worker count and Allure
pytest -n 4 --alluredir=reports/allure-results

# Parallel execution with markers
pytest -n auto -m "smoke" --alluredir=reports/allure-results
```

#### **3. Headless vs Headed Mode**
```bash
# Run in headless mode (default)
pytest --browser-arg="--headless"

# Run in headed mode (visible browser)
pytest --headed

# Run with specific browser
pytest --browser chromium
pytest --browser firefox
pytest --browser webkit

# Run with browser arguments
pytest --browser-arg="--start-maximized" --browser-arg="--disable-web-security"
```

#### **4. Environment Configuration**
```bash
# Run tests on different environments
pytest --base-url="https://partner-qa1.gripinvest.in/"
pytest --base-url="https://partner-staging.gripinvest.in/"

# Run with environment variable
ENV=qa pytest
ENV=staging pytest
ENV=prod pytest
```

#### **5. Feature File Execution**
```bash
# Run specific feature tests
pytest src/test/features/test_login_features.py
pytest src/test/features/test_dashboard_features.py
pytest src/test/features/test_portfolio_features.py
pytest src/test/features/test_api_features.py

# Run multiple feature files
pytest src/test/features/test_login_features.py src/test/features/test_dashboard_features.py

# Run feature files with markers
pytest src/test/features/ -m "smoke"
pytest src/test/features/ -m "ui and not api"
```

### **Custom Script Execution**

#### **1. Using run_tests.py Script**
```bash
# Basic execution with custom script
python scripts/run_tests.py

# Run with parallel execution
python scripts/run_tests.py --parallel

# Run specific test file
python scripts/run_tests.py --test-dir src/test/features/test_login_features.py

# Run with specific markers
python scripts/run_tests.py --markers "smoke and ui"

# Run with Allure reporting
python scripts/run_tests.py --allure-report

# Run in headed mode
python scripts/run_tests.py --headless false

# Run with specific browser
python scripts/run_tests.py --browser firefox
```

#### **2. Shell Script Execution**
```bash
# Make script executable
chmod +x run_tests.sh

# Run all tests
./run_tests.sh

# Run with environment
ENV=qa ./run_tests.sh

# Run specific tests
./run_tests.sh src/test/features/test_login_features.py
```

### **Test Execution Examples**

#### **Smoke Tests**
```bash
# Run smoke tests only
pytest -m smoke --alluredir=reports/allure-results

# Run smoke tests in parallel
pytest -m smoke -n auto --alluredir=reports/allure-results

# Run smoke tests with headed browser
pytest -m smoke --headed --alluredir=reports/allure-results
```

#### **API Tests**
```bash
# Run API tests only
pytest -m api --alluredir=reports/allure-results

# Run API tests in parallel
pytest -m api -n 4 --alluredir=reports/allure-results

# Run specific API test file
pytest src/test/test_api.py --alluredir=reports/allure-results
```

#### **UI Tests**
```bash
# Run UI tests only
pytest -m ui --alluredir=reports/allure-results

# Run UI tests with specific browser
pytest -m ui --browser firefox --alluredir=reports/allure-results

# Run UI tests in headed mode
pytest -m ui --headed --alluredir=reports/allure-results
```

#### **Integration Tests**
```bash
# Run integration tests
pytest -m integration --alluredir=reports/allure-results

# Run integration tests with extended timeout
pytest -m integration --timeout=60 --alluredir=reports/allure-results
```

### **Performance & Debugging**

#### **1. Verbose Output**
```bash
# Run with verbose output
pytest -v

# Run with extra verbose output
pytest -vv

# Run with detailed output
pytest -s -v --tb=long
```

#### **2. Debugging Options**
```bash
# Run with pdb on failure
pytest --pdb

# Run and stop on first failure
pytest -x

# Run and stop after N failures
pytest --maxfail=3

# Run with capture disabled (see print statements)
pytest -s
```

#### **3. Performance Options**
```bash
# Run with timeout
pytest --timeout=300

# Run with memory profiling
pytest --memprof

# Run with performance monitoring
pytest --benchmark-only
```

### **Report Generation**

#### **1. Allure Reports**
```bash
# Generate and serve Allure report
pytest --alluredir=reports/allure-results
allure serve reports/allure-results

# Generate static Allure report
allure generate reports/allure-results -o reports/allure-report --clean

# Open existing Allure report
allure open reports/allure-report
```

#### **2. HTML Reports**
```bash
# Generate HTML report
pytest --html=reports/report.html --self-contained-html

# Generate HTML report with Allure
pytest --html=reports/report.html --alluredir=reports/allure-results
```

#### **3. JUnit XML Reports**
```bash
# Generate JUnit XML report
pytest --junitxml=reports/junit.xml

# Generate both JUnit and Allure
pytest --junitxml=reports/junit.xml --alluredir=reports/allure-results
```

### **Complete Examples**

#### **Full Test Suite Execution**
```bash
# Complete test execution with all features
pytest -n auto --alluredir=reports/allure-results --html=reports/report.html --junitxml=reports/junit.xml -v

# Production-ready test execution
pytest -m "smoke or critical" -n auto --alluredir=reports/allure-results --maxfail=5 --tb=short
```

#### **CI/CD Pipeline Commands**
```bash
# CI/CD smoke test execution
pytest -m smoke -n auto --alluredir=reports/allure-results --tb=line --maxfail=1

# CI/CD full test execution
pytest -n auto --alluredir=reports/allure-results --html=reports/report.html --junitxml=reports/junit.xml --tb=short
```

#### **Local Development Commands**
```bash
# Development with headed browser
pytest -m smoke --headed -s -v

# Quick feedback loop
pytest src/test/features/test_login_features.py --headed -s -v -x

# Debug specific test
pytest src/test/features/test_login_features.py::TestLoginFeatures::test_user_should_be_able_to_login_successfully_with_valid_credentials --headed -s -v --pdb
```

## 📊 **Test Reports**

### **Allure Report Features**
- **Dashboard Overview**: Pass/fail distribution, execution time
- **Test Details**: Step-by-step execution with screenshots
- **Trends**: Historical test performance
- **Filtering**: By status, tags, duration, etc.
- **Export**: PDF, CSV, JSON formats

### **Accessing Reports**
```bash
# Report location
reports/allure-report/index.html

# Open in browser
allure open reports/allure-report
```

## 📍 **Locator Repository Usage**

### **Using Locators in Tests**
```python
from resources.locators.login_locators import LoginLocators

class TestLogin:
    def test_login(self, page):
        locators = LoginLocators()
        
        # Use locators
        page.fill(locators.EMAIL_INPUT, "user@example.com")
        page.click(locators.CONTINUE_BUTTON)
        
        # Dynamic locators
        pin_selector = locators.get_pin_input_selector(0)
        page.fill(pin_selector, "1")
```

### **Adding New Locators**
```python
# resources/locators/new_page_locators.py
class NewPageLocators:
    """Locators for new page"""
    
    # Use data-testid when possible
    SUBMIT_BUTTON = '[data-testid="submit-button"]'
    
    # Fallback selectors
    EMAIL_FIELD = 'input[type="email"], #email, [name="email"]'
    
    # Dynamic selectors
    ITEM_BY_INDEX = '[data-testid="item-{}"]'
    
    @staticmethod
    def get_item_selector(index: int) -> str:
        return NewPageLocators.ITEM_BY_INDEX.format(index)
```

## 🏗️ **Page Object Model**

### **Enhanced Base Page Methods**
```python
from src.main.pages.base_page import BasePage

class MyPage(BasePage):
    def __init__(self, page):
        super().__init__(page)
    
    def perform_action(self):
        # Common actions with Allure steps
        self.click_element("button")
        self.fill_text("input", "text")
        self.verify_element_visible("element")
        self.take_screenshot("action_completed")
```

### **Available Base Methods**
- **Actions**: `click_element()`, `fill_text()`, `select_option()`, `check_checkbox()`
- **Validation**: `verify_element_visible()`, `verify_text_present()`, `verify_url_equals()`
- **Utilities**: `wait_for_element()`, `get_element_text()`, `take_screenshot()`
- **Navigation**: `navigate_to()`, `go_back()`, `refresh_page()`
- **Advanced**: `drag_and_drop()`, `upload_file()`, `switch_to_frame()`

## 🧪 **Writing Tests**

### **BDD-Style Test Names**
```python
class TestLoginFeatures:
    def test_user_should_be_able_to_login_successfully_with_valid_credentials(self, page):
        """Test successful login with valid credentials"""
        # Test implementation
    
    def test_user_should_not_be_able_to_login_with_invalid_email(self, page):
        """Test login with invalid email"""
        # Test implementation
```

### **Using Page Objects**
```python
from src.main.pages.login_page import LoginPage

def test_login_flow(page):
    login_page = LoginPage(page)
    
    # Complete login flow
    login_page.complete_login_flow("user@example.com", "password", "123456")
    
    # Verify success
    login_page.verify_login_successful()
```

### **Test Data Management**
```python
# src/test/data/test_users.json
{
    "valid_user": {
        "email": "user@example.com",
        "password": "password123",
        "pin": "123456"
    }
}
```

## 🔧 **Configuration**

### **Environment Configuration**
```python
# src/main/constants/constants.py
ENVIRONMENTS = {
    'qa': {
        'base_url': 'https://partner-qa1.gripinvest.in/',
        'timeout': 30000
    },
    'staging': {
        'base_url': 'https://partner-staging.gripinvest.in/',
        'timeout': 30000
    }
}
```

### **Pytest Configuration**
```ini
# pytest.ini
[tool:pytest]
markers =
    smoke: Smoke tests
    ui: UI tests
    api: API tests
    slow: Slow running tests
```

## 📈 **CI/CD Integration**

### **GitHub Actions**
```yaml
# .github/workflows/test.yml
name: Test Automation
on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - name: Setup Python
        uses: actions/setup-python@v2
        with:
          python-version: '3.11'
      - name: Install dependencies
        run: |
          pip install -r requirements.txt
          playwright install
      - name: Run tests
        run: |
          python scripts/run_tests.py --parallel --allure-report
      - name: Upload Allure results
        uses: actions/upload-artifact@v2
        with:
          name: allure-results
          path: reports/allure-results/
```

## 🎯 **Best Practices**

### **1. Locator Strategy**
- **Priority 1**: `data-testid` attributes
- **Priority 2**: Semantic selectors (aria-label, role)
- **Priority 3**: ID selectors
- **Priority 4**: CSS selectors
- **Avoid**: XPath (unless necessary)

### **2. Test Organization**
- **Feature-based structure**
- **Descriptive test names**
- **Proper test data management**
- **Reusable page objects**

### **3. Reporting**
- **Use Allure steps** for detailed reporting
- **Attach screenshots** on failures
- **Include test data** in reports
- **Regular report analysis**

### **4. Maintenance**
- **Centralized locators**
- **Regular dependency updates**
- **Code reviews**
- **Performance monitoring**

## 🚀 **Scaling the Framework**

### **Adding New Pages**
1. **Create locators** in `resources/locators/`
2. **Create page object** in `src/main/pages/`
3. **Write tests** in `src/test/features/`
4. **Update documentation**

### **Adding New Features**
1. **Extend base page** with new methods
2. **Create feature-specific locators**
3. **Implement page objects**
4. **Write comprehensive tests**

## 📞 **Support & Contributing**

### **Getting Help**
- **Documentation**: Check this README
- **Issues**: Create GitHub issues
- **Discussions**: Use GitHub discussions

### **Contributing**
1. **Fork the repository**
2. **Create feature branch**
3. **Follow coding standards**
4. **Add tests for new features**
5. **Update documentation**
6. **Submit pull request**

## 📊 **Performance Metrics**

- **Test Execution**: ~40 seconds for 10 tests (parallel)
- **Report Generation**: ~5 seconds
- **Success Rate**: 90%+ (login tests)
- **Maintenance**: Low (centralized locators)

---

**🎉 Happy Testing! 🎉** 