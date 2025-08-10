#!/usr/bin/env python3
"""
Environment Configuration Demo Script

This script demonstrates how to use the environment configuration system
to switch between different environments (QA, Staging, Dev, Prod).
"""

import sys
import os
from pathlib import Path

# Add project root to Python path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from src.main.config.environments import (
    switch_environment, 
    list_environments, 
    get_current_environment,
    get_base_url,
    get_test_credentials,
    get_browser_config,
    get_report_config,
    validate_environment
)


def demo_environment_switching():
    """Demonstrate environment switching functionality"""
    
    print("🌍 Partner Portal Environment Configuration Demo")
    print("=" * 50)
    
    # List all available environments
    print("\n📋 Available Environments:")
    environments = list_environments()
    for env, name in environments.items():
        print(f"   {env}: {name}")
    
    # Demo each environment
    for env in environments.keys():
        print(f"\n🔄 Switching to {env.upper()} environment...")
        switch_environment(env)
        
        # Display environment info
        print(f"   Current Environment: {get_current_environment()}")
        print(f"   Base URL: {get_base_url()}")
        
        # Display test credentials
        credentials = get_test_credentials()
        print(f"   Test User Email: {credentials['email']}")
        print(f"   Test User Password: {'*' * len(credentials['password'])}")
        print(f"   Test User PIN: {credentials['pin']}")
        
        # Display browser config
        browser_config = get_browser_config()
        print(f"   Browser Type: {browser_config['browser_type']}")
        print(f"   Headless Mode: {browser_config['headless']}")
        print(f"   Timeout: {browser_config['timeout']} seconds")
        
        # Display report config
        report_config = get_report_config()
        print(f"   Screenshot Directory: {report_config['screenshot_dir']}")
        print(f"   Report Directory: {report_config['report_dir']}")
        
        # Validate environment
        is_valid = validate_environment()
        print(f"   Environment Valid: {'✅' if is_valid else '❌'}")
        
        print("-" * 30)


def demo_environment_variables():
    """Demonstrate environment variable usage"""
    
    print("\n🔧 Environment Variables Demo")
    print("=" * 30)
    
    # Switch to QA environment
    switch_environment("qa")
    
    print("Environment variables set for QA:")
    print(f"   TEST_ENV: {os.getenv('TEST_ENV')}")
    print(f"   BASE_URL: {os.getenv('BASE_URL')}")
    print(f"   API_BASE_URL: {os.getenv('API_BASE_URL')}")
    print(f"   BROWSER_TYPE: {os.getenv('BROWSER_TYPE')}")
    print(f"   HEADLESS: {os.getenv('HEADLESS')}")
    print(f"   TIMEOUT: {os.getenv('TIMEOUT')}")


def demo_test_execution():
    """Demonstrate how to run tests with different environments"""
    
    print("\n🧪 Test Execution Demo")
    print("=" * 30)
    
    print("To run tests against different environments:")
    print()
    print("   # Run against QA environment (default)")
    print("   python scripts/run_tests.py")
    print()
    print("   # Run against Staging environment")
    print("   python scripts/run_tests.py --env staging")
    print()
    print("   # Run against Development environment")
    print("   python scripts/run_tests.py --env dev")
    print()
    print("   # Run against Production environment")
    print("   python scripts/run_tests.py --env prod")
    print()
    print("   # List all available environments")
    print("   python scripts/run_tests.py --list-environments")
    print()
    print("   # Run specific test with environment")
    print("   python scripts/run_tests.py --env qa --markers smoke")
    print("   python scripts/run_tests.py --env staging --test-dir src/test/features")


def main():
    """Main demo function"""
    
    try:
        demo_environment_switching()
        demo_environment_variables()
        demo_test_execution()
        
        print("\n✅ Environment configuration demo completed successfully!")
        print("\n💡 Tips:")
        print("   - Use --env flag to specify environment when running tests")
        print("   - Environment-specific reports and screenshots are saved separately")
        print("   - Each environment has its own credentials and configurations")
        print("   - Use validate_environment() to check if environment is accessible")
        
    except Exception as e:
        print(f"❌ Demo failed: {e}")
        return 1
    
    return 0


if __name__ == "__main__":
    sys.exit(main()) 