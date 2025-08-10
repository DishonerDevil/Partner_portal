import pytest
from src.main.utils.db_utils import DatabaseConnection
import allure

@pytest.mark.db
def test_db_connection():
    """Test MySQL database connection and simple query"""
    with allure.step("Verify MySQL database connection"):
        try:
            db = DatabaseConnection(environment='qa')
            results = db.execute_query("SELECT 1 AS test_result")
            assert results, "No results returned from query"
            assert results[0]['test_result'] == 1, "Expected query result '1'"
            with allure.step("Query Result"):
                allure.attach(str(results), name="Query Results", attachment_type=allure.attachment_type.JSON)
        except Exception as e:
            allure.attach(str(e), name="Error", attachment_type=allure.attachment_type.TEXT)
            raise AssertionError(f"Database connection failed: {e}")