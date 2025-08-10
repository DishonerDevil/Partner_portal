"""
Database Utilities for MySQL
Provides utility functions for database operations
"""
import mysql.connector
from mysql.connector import Error
from typing import Dict, List, Any, Optional
import logging
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

logger = logging.getLogger(__name__)


class DatabaseUtils:
    """Database utility class for MySQL operations"""
    
    def __init__(self, environment: str = 'qa'):
        """Initialize database connection for QA environment"""
        self.environment = environment
        self.connection_params = {
            'host': os.getenv('DB_HOST', 'gi-qa-cluster.cluster-ro-crbrwiuivuyd.ap-south-1.rds.amazonaws.com'),
            'port': int(os.getenv('DB_PORT', '3306')),
            'database': os.getenv('DB_NAME', 'Grip-QA-Database'),
            'user': os.getenv('DB_USER', 'gripalpha'),
            'password': os.getenv('DB_PASSWORD', '')
        }
        self.connection = None
        
        logger.info(f"DatabaseUtils initialized for {environment} environment")
    
    def connect(self):
        """Establish database connection"""
        try:
            self.connection = mysql.connector.connect(**self.connection_params)
            logger.info("MySQL database connection established successfully")
            return True
        except Error as e:
            logger.error(f"Failed to connect to MySQL database: {e}")
            raise
    
    def disconnect(self):
        """Close database connection"""
        if self.connection and self.connection.is_connected():
            self.connection.close()
            logger.info("MySQL database connection closed")
    
    def execute_query(self, query: str, params: tuple = None, fetch: bool = True) -> List[Dict[str, Any]]:
        """Execute a database query"""
        cursor = None
        try:
            if not self.connection or not self.connection.is_connected():
                self.connect()
            
            cursor = self.connection.cursor(dictionary=True)
            cursor.execute(query, params or ())
            
            if fetch:
                results = cursor.fetchall()
                return results
            else:
                self.connection.commit()
                return []
                
        except Error as e:
            logger.error(f"Query execution failed: {e}")
            if self.connection:
                self.connection.rollback()
            raise
        finally:
            if cursor:
                cursor.close()
    
    def check_db_connection(self) -> bool:
        """Check database connection"""
        try:
            query = "SELECT 1 as connection_status"
            result = self.execute_query(query)
            return len(result) > 0 and result[0]['connection_status'] == 1
        except Exception as e:
            logger.error(f"Connection check failed: {e}")
            return False
    
    def get_system_stats(self) -> Dict[str, Any]:
        """Get system statistics"""
        try:
            query = """
            SELECT 
                (SELECT COUNT(*) FROM information_schema.tables WHERE table_schema = DATABASE()) as table_count,
                (SELECT COUNT(*) FROM information_schema.columns WHERE table_schema = DATABASE()) as column_count,
                DATABASE() as current_database,
                USER() as current_user,
                VERSION() as mysql_version
            """
            result = self.execute_query(query)
            return result[0] if result else {}
        except Exception as e:
            logger.error(f"Failed to get system stats: {e}")
            raise
    
    def verify_user_exists(self, email: str) -> bool:
        """Check if user exists in database"""
        try:
            query = "SELECT COUNT(*) as count FROM users WHERE email = %s"
            result = self.execute_query(query, (email,))
            return result[0]['count'] > 0 if result else False
        except Exception as e:
            logger.error(f"Failed to verify user: {e}")
            return False
    
    def get_user_by_email(self, email: str) -> Optional[Dict[str, Any]]:
        """Get user by email"""
        try:
            query = "SELECT * FROM users WHERE email = %s"
            results = self.execute_query(query, (email,))
            return results[0] if results else None
        except Exception as e:
            logger.error(f"Failed to get user: {e}")
            return None
    
    def __enter__(self):
        """Context manager entry"""
        self.connect()
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """Context manager exit"""
        self.disconnect()


# Backward compatibility - alias DatabaseUtils as DatabaseConnection
DatabaseConnection = DatabaseUtils