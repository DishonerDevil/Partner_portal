"""
Database queries for user functionality
Contains all SQL queries related to user authentication, profiles, and sessions
"""


class UserQueries:
    """User-related database queries"""
    
    # ==================== AUTHENTICATION QUERIES ====================
    
    # Login and Authentication
    VERIFY_USER_CREDENTIALS = """
        SELECT id, name, email, password_hash, role, status, last_login
        FROM users 
        WHERE email = %s AND status = 'active'
    """
    
    UPDATE_LAST_LOGIN = """
        UPDATE users 
        SET last_login = NOW(), updated_at = NOW()
        WHERE id = %s
    """
    
    GET_USER_SESSION = """
        SELECT user_id, session_token, expires_at, created_at
        FROM user_sessions 
        WHERE session_token = %s AND expires_at > NOW()
    """
    
    CREATE_USER_SESSION = """
        INSERT INTO user_sessions (user_id, session_token, expires_at, created_at)
        VALUES (%s, %s, %s, NOW())
    """
    
    DELETE_USER_SESSION = """
        DELETE FROM user_sessions 
        WHERE session_token = %s
    """
    
    DELETE_EXPIRED_SESSIONS = """
        DELETE FROM user_sessions 
        WHERE expires_at <= NOW()
    """
    
    # ==================== USER PROFILE QUERIES ====================
    
    GET_USER_PROFILE = """
        SELECT u.id, u.name, u.email, u.phone, u.role, u.status, u.created_at,
               p.avatar_url, p.bio, p.preferences, p.kyc_status
        FROM users u
        LEFT JOIN user_profiles p ON u.id = p.user_id
        WHERE u.id = %s
    """
    
    UPDATE_USER_PROFILE = """
        UPDATE user_profiles 
        SET avatar_url = %s, bio = %s, preferences = %s, updated_at = NOW()
        WHERE user_id = %s
    """
    
    CREATE_USER_PROFILE = """
        INSERT INTO user_profiles (user_id, avatar_url, bio, preferences, kyc_status, created_at)
        VALUES (%s, %s, %s, %s, 'pending', NOW())
    """
    
    # ==================== PASSWORD MANAGEMENT ====================
    
    UPDATE_PASSWORD = """
        UPDATE users 
        SET password_hash = %s, updated_at = NOW()
        WHERE id = %s
    """
    
    GET_PASSWORD_RESET_TOKEN = """
        SELECT user_id, token, expires_at, used
        FROM password_reset_tokens 
        WHERE token = %s AND expires_at > NOW() AND used = false
    """
    
    CREATE_PASSWORD_RESET_TOKEN = """
        INSERT INTO password_reset_tokens (user_id, token, expires_at, created_at)
        VALUES (%s, %s, %s, NOW())
    """
    
    MARK_PASSWORD_RESET_TOKEN_USED = """
        UPDATE password_reset_tokens 
        SET used = true, used_at = NOW()
        WHERE token = %s
    """
    
    # ==================== TWO-FACTOR AUTHENTICATION ====================
    
    GET_2FA_SECRET = """
        SELECT two_factor_secret, two_factor_enabled
        FROM users 
        WHERE id = %s
    """
    
    UPDATE_2FA_SECRET = """
        UPDATE users 
        SET two_factor_secret = %s, two_factor_enabled = true, updated_at = NOW()
        WHERE id = %s
    """
    
    DISABLE_2FA = """
        UPDATE users 
        SET two_factor_secret = NULL, two_factor_enabled = false, updated_at = NOW()
        WHERE id = %s
    """
    
    # ==================== USER PREFERENCES ====================
    
    GET_USER_PREFERENCES = """
        SELECT preferences
        FROM user_profiles 
        WHERE user_id = %s
    """
    
    UPDATE_USER_PREFERENCES = """
        UPDATE user_profiles 
        SET preferences = %s, updated_at = NOW()
        WHERE user_id = %s
    """
    
    # ==================== USER ACTIVITY ====================
    
    LOG_USER_ACTIVITY = """
        INSERT INTO user_activity_logs (user_id, activity_type, description, ip_address, user_agent, created_at)
        VALUES (%s, %s, %s, %s, %s, NOW())
    """
    
    GET_USER_ACTIVITY = """
        SELECT activity_type, description, ip_address, created_at
        FROM user_activity_logs 
        WHERE user_id = %s
        ORDER BY created_at DESC
        LIMIT %s
    """
    
    # ==================== USER NOTIFICATIONS ====================
    
    GET_USER_NOTIFICATIONS = """
        SELECT id, title, message, type, read_status, created_at
        FROM user_notifications 
        WHERE user_id = %s
        ORDER BY created_at DESC
        LIMIT %s
    """
    
    MARK_NOTIFICATION_READ = """
        UPDATE user_notifications 
        SET read_status = true, read_at = NOW()
        WHERE id = %s AND user_id = %s
    """
    
    CREATE_NOTIFICATION = """
        INSERT INTO user_notifications (user_id, title, message, type, created_at)
        VALUES (%s, %s, %s, %s, NOW())
    """
    
    # ==================== USER PERMISSIONS ====================
    
    GET_USER_PERMISSIONS = """
        SELECT p.permission_name, p.description
        FROM user_permissions up
        JOIN permissions p ON up.permission_id = p.id
        WHERE up.user_id = %s
    """
    
    CHECK_USER_PERMISSION = """
        SELECT COUNT(*) as has_permission
        FROM user_permissions up
        JOIN permissions p ON up.permission_id = p.id
        WHERE up.user_id = %s AND p.permission_name = %s
    """ 