"""
Database queries for admin functionality
Contains all SQL queries related to admin operations and user management
"""


class AdminQueries:
    """Admin-related database queries"""
    
    # ==================== USER MANAGEMENT QUERIES ====================
    
    # User Creation and Retrieval
    GET_USER_BY_EMAIL = """
        SELECT id, name, email, phone, role, reporting_to, status, created_at, updated_at
        FROM users 
        WHERE email = %s
    """
    
    GET_USER_BY_ID = """
        SELECT id, name, email, phone, role, reporting_to, status, created_at, updated_at
        FROM users 
        WHERE id = %s
    """
    
    CREATE_NEW_USER = """
        INSERT INTO users (name, email, phone, role, reporting_to, status, created_at)
        VALUES (%s, %s, %s, %s, %s, 'active', NOW())
        RETURNING id
    """
    
    GET_ALL_USERS = """
        SELECT id, name, email, phone, role, reporting_to, status, created_at, updated_at
        FROM users 
        ORDER BY created_at DESC
    """
    
    GET_USERS_BY_ROLE = """
        SELECT id, name, email, phone, role, reporting_to, status, created_at
        FROM users 
        WHERE role = %s
        ORDER BY created_at DESC
    """
    
    # User Updates
    UPDATE_USER_STATUS = """
        UPDATE users 
        SET status = %s, updated_at = NOW()
        WHERE id = %s
    """
    
    UPDATE_USER_ROLE = """
        UPDATE users 
        SET role = %s, updated_at = NOW()
        WHERE id = %s
    """
    
    UPDATE_USER_REPORTING_TO = """
        UPDATE users 
        SET reporting_to = %s, updated_at = NOW()
        WHERE id = %s
    """
    
    UPDATE_USER_DETAILS = """
        UPDATE users 
        SET name = %s, email = %s, phone = %s, role = %s, reporting_to = %s, updated_at = NOW()
        WHERE id = %s
    """
    
    # User Deletion
    DELETE_USER = """
        DELETE FROM users 
        WHERE id = %s
    """
    
    SOFT_DELETE_USER = """
        UPDATE users 
        SET status = 'deleted', updated_at = NOW()
        WHERE id = %s
    """
    
    # ==================== VERIFICATION QUERIES ====================
    
    VERIFY_USER_EXISTS = """
        SELECT COUNT(*) as count 
        FROM users 
        WHERE email = %s
    """
    
    VERIFY_USER_EXISTS_BY_ID = """
        SELECT COUNT(*) as count 
        FROM users 
        WHERE id = %s
    """
    
    GET_USER_COUNT_BY_ROLE = """
        SELECT role, COUNT(*) as count 
        FROM users 
        WHERE status = 'active'
        GROUP BY role
    """
    
    GET_TOTAL_USER_COUNT = """
        SELECT COUNT(*) as total_count 
        FROM users 
        WHERE status = 'active'
    """
    
    # ==================== REPORTING QUERIES ====================
    
    GET_USERS_CREATED_IN_DATE_RANGE = """
        SELECT id, name, email, role, created_at
        FROM users 
        WHERE created_at BETWEEN %s AND %s
        ORDER BY created_at DESC
    """
    
    GET_RECENT_USERS = """
        SELECT id, name, email, role, created_at
        FROM users 
        WHERE created_at >= NOW() - INTERVAL '7 days'
        ORDER BY created_at DESC
    """
    
    GET_USERS_BY_REPORTING_MANAGER = """
        SELECT id, name, email, phone, role, created_at
        FROM users 
        WHERE reporting_to = %s
        ORDER BY created_at DESC
    """
    
    # ==================== SEARCH QUERIES ====================
    
    SEARCH_USERS_BY_NAME = """
        SELECT id, name, email, phone, role, status
        FROM users 
        WHERE name ILIKE %s
        ORDER BY name
    """
    
    SEARCH_USERS_BY_EMAIL = """
        SELECT id, name, email, phone, role, status
        FROM users 
        WHERE email ILIKE %s
        ORDER BY email
    """
    
    SEARCH_USERS_BY_PHONE = """
        SELECT id, name, email, phone, role, status
        FROM users 
        WHERE phone LIKE %s
        ORDER BY phone
    """
    
    # ==================== BULK OPERATIONS ====================
    
    GET_USERS_FOR_BULK_UPDATE = """
        SELECT id, name, email, role, status
        FROM users 
        WHERE id IN %s
    """
    
    BULK_UPDATE_USER_STATUS = """
        UPDATE users 
        SET status = %s, updated_at = NOW()
        WHERE id IN %s
    """
    
    BULK_UPDATE_USER_ROLE = """
        UPDATE users 
        SET role = %s, updated_at = NOW()
        WHERE id IN %s
    """ 