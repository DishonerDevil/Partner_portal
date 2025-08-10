#!/usr/bin/env python3
"""
Test Runner for Partner Portal Automation with Pytest and Allure Reporting
"""
import os
import sys
import subprocess
import argparse
from pathlib import Path
import shutil
import datetime

# Add project root to Python path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

def run_pytest_tests(test_dir: str = "src/test", pattern: str = "test_*.py", markers: str | None = None, 
                    parallel: bool = False, headless: bool = True, browser: str = "chromium",
                    allure_results: bool = True, allure_report: bool = False):
    """Run Pytest tests with optional Allure reporting"""
    cmd = ["pytest", test_dir, "-v"]
    
    if pattern != "test_*.py":
        cmd.extend(["-k", pattern])
    
    if markers:
        cmd.extend(["-m", markers])
    
    if parallel:
        cmd.extend(["-n", "auto"])
    
    # Add Allure results collection
    if allure_results:
        cmd.extend(["--alluredir", "reports/allure-results"])
    
    # Set environment variables
    env = os.environ.copy()
    env["HEADLESS"] = str(headless).lower()
    env["BROWSER_TYPE"] = browser
    
    print(f"Running Pytest tests with command: {' '.join(cmd)}")
    print(f"Environment: HEADLESS={headless}, BROWSER={browser}")
    print(f"Allure Results: {allure_results}, Allure Report: {allure_report}")
    
    try:
        result = subprocess.run(cmd, check=True, capture_output=True, text=True, env=env)
        print("✅ All tests completed!")
        
        # Generate Allure report if requested
        if allure_report and allure_results:
            generate_allure_report()
        
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Tests failed with exit code {e.returncode}")
        print(f"STDOUT: {e.stdout}")
        print(f"STDERR: {e.stderr}")
        
        # Generate Allure report even on failure if requested
        if allure_report and allure_results:
            generate_allure_report()
        
        return False

def generate_allure_report():
    """Generate Allure report from results"""
    print("📊 Generating Allure report...")
    try:
        # Create reports directory if it doesn't exist
        Path("reports/allure-report").mkdir(parents=True, exist_ok=True)
        
        # Generate report
        cmd = ["allure", "generate", "reports/allure-results", "--clean", "-o", "reports/allure-report"]
        result = subprocess.run(cmd, check=True, capture_output=True, text=True)
        print("✅ Allure report generated successfully!")
        print("📁 Report location: reports/allure-report/index.html")
        
        # Open report in browser
        open_allure_report()
        
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to generate Allure report: {e}")
        print(f"STDERR: {e.stderr}")

def open_allure_report():
    """Open Allure report in browser"""
    try:
        cmd = ["allure", "open", "reports/allure-report"]
        subprocess.Popen(cmd)
        print("🌐 Allure report opened in browser")
    except Exception as e:
        print(f"⚠️  Could not open Allure report automatically: {e}")
        print("📁 You can manually open: reports/allure-report/index.html")

def install_playwright_browsers():
    """Install Playwright browsers"""
    print("Installing Playwright browsers...")
    try:
        subprocess.run(["playwright", "install"], check=True)
        print("✅ Playwright browsers installed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install Playwright browsers: {e}")
        return False

def setup_project_structure():
    """Setup project directories"""
    print("📁 Setting up project structure...")
    directories = [
        "reports/allure-results",
        "reports/allure-report", 
        "screenshots",
        "logs"
    ]
    
    for directory in directories:
        Path(directory).mkdir(parents=True, exist_ok=True)
    
    print("✅ Project structure setup complete!")

def backup_and_clean_allure_results():
    """
    Backup the current Allure results to a timestamped folder, then clean the results directory.
    This allows for both clean runs and historical trend analysis.
    """
    results_dir = "reports/allure-results"
    backup_dir = f"reports/allure-history/allure-results-{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}"
    if os.path.exists(results_dir) and os.listdir(results_dir):
        os.makedirs("reports/allure-history", exist_ok=True)
        shutil.copytree(results_dir, backup_dir)
        shutil.rmtree(results_dir)
    os.makedirs(results_dir, exist_ok=True)

def main():
    parser = argparse.ArgumentParser(description="Run Partner Portal Automation Tests with Pytest and Allure")
    parser.add_argument("--test-dir", default="src/test",
                       help="Test directory (default: src/test)")
    parser.add_argument("--pattern", default="test_*.py", 
                       help="Test pattern (default: test_*.py)")
    parser.add_argument("--markers", help="Test markers to run (e.g., smoke, ui, api, integrated, performance)")
    parser.add_argument("--parallel", action="store_true", 
                       help="Run tests in parallel")
    parser.add_argument("--headless", action="store_true", default=True,
                       help="Run browser in headless mode (default: True)")
    parser.add_argument("--browser", choices=["chromium", "firefox", "webkit"], 
                       default="chromium", help="Browser to use (default: chromium)")
    parser.add_argument("--install-browsers", action="store_true",
                       help="Install Playwright browsers before running tests")
    parser.add_argument("--setup", action="store_true",
                       help="Setup project structure (create directories)")
    parser.add_argument("--no-allure-results", action="store_true",
                       help="Disable Allure results collection")
    parser.add_argument("--allure-report", action="store_true",
                       help="Generate and open Allure report after tests")
    parser.add_argument("--allure-only", action="store_true",
                       help="Generate Allure report from existing results (don't run tests)")
    parser.add_argument("--env", choices=["qa", "staging", "dev", "prod"], default="qa",
                       help="Environment to run tests against (default: qa)")
    parser.add_argument("--list-environments", action="store_true",
                       help="List available environments and exit")
    
    args = parser.parse_args()
    
    # Ensure virtual environment is activated
    if not os.environ.get('VIRTUAL_ENV'):
        print("⚠️  Warning: Virtual environment not detected. Please activate it first:")
        print("   source venv/bin/activate")
        print("   Then run this script again.")
        return 1
    
    # Set Python path
    os.environ['PYTHONPATH'] = f"{os.environ.get('PYTHONPATH', '')}:{project_root}"
    
    # Import environment manager
    from src.main.config.environments import switch_environment, list_environments
    
    # List environments if requested
    if args.list_environments:
        environments = list_environments()
        print("🌍 Available Environments:")
        for env, name in environments.items():
            print(f"   {env}: {name}")
        return 0
    
    # Switch to specified environment
    print(f"🌍 Switching to environment: {args.env}")
    switch_environment(args.env)
    
    # Setup project structure if requested
    if args.setup:
        setup_project_structure()
        return 0
    
    # Generate Allure report only if requested
    if args.allure_only:
        generate_allure_report()
        return 0
    
    # Install browsers if requested
    if args.install_browsers:
        if not install_playwright_browsers():
            return 1
    
    # Backup and clean Allure results before running tests
    if not args.no_allure_results:
        backup_and_clean_allure_results()
    
    # Run tests
    success = run_pytest_tests(
        args.test_dir, 
        args.pattern, 
        args.markers, 
        args.parallel, 
        args.headless, 
        args.browser,
        not args.no_allure_results,
        args.allure_report
    )
    
    return 0 if success else 1

if __name__ == "__main__":
    sys.exit(main()) 