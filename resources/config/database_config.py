"""
Database Configuration
Contains database connection parameters for different environments
"""
import os
from typing import Dict, Any


class DatabaseConfig:
    """Database configuration for different environments"""
    
    # ==================== ENVIRONMENT CONFIGURATIONS ====================
    
    @staticmethod
    def get_qa_config() -> Dict[str, Any]:
        """Get QA environment database configuration"""
        return {
            'host': os.getenv('DB_QA_HOST', 'localhost'),
            'port': int(os.getenv('DB_QA_PORT', '5432')),
            'database': os.getenv('DB_QA_NAME', 'partner_portal_qa'),
            'user': os.getenv('DB_QA_USER', 'postgres'),
            'password': os.getenv('DB_QA_PASSWORD', 'password'),
            'schema': os.getenv('DB_QA_SCHEMA', 'public')
        }
    
    @staticmethod
    def get_staging_config() -> Dict[str, Any]:
        """Get staging environment database configuration"""
        return {
            'host': os.getenv('DB_STAGING_HOST', 'localhost'),
            'port': int(os.getenv('DB_STAGING_PORT', '5432')),
            'database': os.getenv('DB_STAGING_NAME', 'partner_portal_staging'),
            'user': os.getenv('DB_STAGING_USER', 'postgres'),
            'password': os.getenv('DB_STAGING_PASSWORD', 'password'),
            'schema': os.getenv('DB_STAGING_SCHEMA', 'public')
        }
    
    @staticmethod
    def get_dev_config() -> Dict[str, Any]:
        """Get development environment database configuration"""
        return {
            'host': os.getenv('DB_DEV_HOST', 'localhost'),
            'port': int(os.getenv('DB_DEV_PORT', '5432')),
            'database': os.getenv('DB_DEV_NAME', 'partner_portal_dev'),
            'user': os.getenv('DB_DEV_USER', 'postgres'),
            'password': os.getenv('DB_DEV_PASSWORD', 'password'),
            'schema': os.getenv('DB_DEV_SCHEMA', 'public')
        }
    
    @staticmethod
    def get_prod_config() -> Dict[str, Any]:
        """Get production environment database configuration"""
        return {
            'host': os.getenv('DB_PROD_HOST', 'localhost'),
            'port': int(os.getenv('DB_PROD_PORT', '5432')),
            'database': os.getenv('DB_PROD_NAME', 'partner_portal_prod'),
            'user': os.getenv('DB_PROD_USER', 'postgres'),
            'password': os.getenv('DB_PROD_PASSWORD', 'password'),
            'schema': os.getenv('DB_PROD_SCHEMA', 'public')
        }
    
    # ==================== CONNECTION STRING GENERATORS ====================
    
    @staticmethod
    def get_connection_string(config: Dict[str, Any]) -> str:
        """Generate PostgreSQL connection string from config"""
        return f"postgresql://{config['user']}:{config['password']}@{config['host']}:{config['port']}/{config['database']}"
    
    @staticmethod
    def get_psycopg2_params(config: Dict[str, Any]) -> Dict[str, Any]:
        """Get psycopg2 connection parameters from config"""
        return {
            'host': config['host'],
            'port': config['port'],
            'database': config['database'],
            'user': config['user'],
            'password': config['password']
        }
    
    # ==================== ENVIRONMENT SWITCHER ====================
    
    @staticmethod
    def get_config_for_environment(env: str) -> Dict[str, Any]:
        """Get database configuration for specified environment"""
        env_configs = {
            'qa': DatabaseConfig.get_qa_config,
            'staging': DatabaseConfig.get_staging_config,
            'dev': DatabaseConfig.get_dev_config,
            'prod': DatabaseConfig.get_prod_config
        }
        
        if env not in env_configs:
            raise ValueError(f"Unknown environment: {env}. Available: {list(env_configs.keys())}")
        
        return env_configs[env]()
    
    # ==================== VALIDATION ====================
    
    @staticmethod
    def validate_config(config: Dict[str, Any]) -> bool:
        """Validate database configuration"""
        required_keys = ['host', 'port', 'database', 'user', 'password']
        
        for key in required_keys:
            if key not in config or not config[key]:
                raise ValueError(f"Missing or empty database configuration: {key}")
        
        if not isinstance(config['port'], int) or config['port'] <= 0:
            raise ValueError("Port must be a positive integer")
        
        return True 