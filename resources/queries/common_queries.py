"""
Common database queries
Contains reusable SQL queries that can be used across different modules
"""


class CommonQueries:
    """Common and reusable database queries"""
    
    # ==================== SYSTEM QUERIES ====================
    
    # Database Health and Status
    CHECK_DB_CONNECTION = """
        SELECT 1 as connection_status
    """
    
    GET_DB_VERSION = """
        SELECT version()
    """
    
    GET_TABLE_COUNT = """
        SELECT COUNT(*) as table_count 
        FROM information_schema.tables 
        WHERE table_schema = 'public'
    """
    
    GET_TABLE_NAMES = """
        SELECT table_name 
        FROM information_schema.tables 
        WHERE table_schema = 'public'
        ORDER BY table_name
    """
    
    # ==================== AUDIT AND LOGGING QUERIES ====================
    
    # Audit Trail
    CREATE_AUDIT_LOG = """
        INSERT INTO audit_logs (user_id, action, table_name, record_id, old_values, new_values, ip_address, created_at)
        VALUES (%s, %s, %s, %s, %s, %s, %s, NOW())
    """
    
    GET_AUDIT_LOGS = """
        SELECT user_id, action, table_name, record_id, old_values, new_values, ip_address, created_at
        FROM audit_logs 
        WHERE table_name = %s AND record_id = %s
        ORDER BY created_at DESC
    """
    
    GET_USER_AUDIT_LOGS = """
        SELECT action, table_name, record_id, old_values, new_values, ip_address, created_at
        FROM audit_logs 
        WHERE user_id = %s
        ORDER BY created_at DESC
        LIMIT %s
    """
    
    # ==================== CONFIGURATION QUERIES ====================
    
    # System Configuration
    GET_SYSTEM_CONFIG = """
        SELECT config_key, config_value, description, updated_at
        FROM system_config 
        WHERE config_key = %s
    """
    
    UPDATE_SYSTEM_CONFIG = """
        UPDATE system_config 
        SET config_value = %s, updated_at = NOW()
        WHERE config_key = %s
    """
    
    GET_ALL_CONFIG = """
        SELECT config_key, config_value, description, updated_at
        FROM system_config 
        ORDER BY config_key
    """
    
    # ==================== NOTIFICATION QUERIES ====================
    
    # System Notifications
    CREATE_SYSTEM_NOTIFICATION = """
        INSERT INTO system_notifications (title, message, type, priority, target_users, created_at)
        VALUES (%s, %s, %s, %s, %s, NOW())
    """
    
    GET_SYSTEM_NOTIFICATIONS = """
        SELECT id, title, message, type, priority, target_users, created_at
        FROM system_notifications 
        WHERE created_at >= NOW() - INTERVAL '30 days'
        ORDER BY created_at DESC
    """
    
    # ==================== FILE MANAGEMENT QUERIES ====================
    
    # File Uploads and Documents
    SAVE_FILE_RECORD = """
        INSERT INTO file_uploads (user_id, file_name, file_path, file_size, file_type, upload_purpose, created_at)
        VALUES (%s, %s, %s, %s, %s, %s, NOW())
        RETURNING id
    """
    
    GET_USER_FILES = """
        SELECT id, file_name, file_path, file_size, file_type, upload_purpose, created_at
        FROM file_uploads 
        WHERE user_id = %s
        ORDER BY created_at DESC
    """
    
    DELETE_FILE_RECORD = """
        DELETE FROM file_uploads 
        WHERE id = %s AND user_id = %s
    """
    
    # ==================== SEARCH AND FILTER QUERIES ====================
    
    # Generic Search
    SEARCH_BY_TEXT = """
        SELECT id, name, description, created_at
        FROM {table_name}
        WHERE name ILIKE %s OR description ILIKE %s
        ORDER BY created_at DESC
        LIMIT %s
    """
    
    GET_PAGINATED_RESULTS = """
        SELECT *
        FROM {table_name}
        WHERE {where_condition}
        ORDER BY {order_by}
        LIMIT %s OFFSET %s
    """
    
    GET_TOTAL_COUNT = """
        SELECT COUNT(*) as total_count
        FROM {table_name}
        WHERE {where_condition}
    """
    
    # ==================== BATCH OPERATIONS ====================
    
    # Batch Processing
    BATCH_INSERT = """
        INSERT INTO {table_name} ({columns})
        VALUES {values}
    """
    
    BATCH_UPDATE = """
        UPDATE {table_name}
        SET {set_clause}
        WHERE id IN ({id_list})
    """
    
    BATCH_DELETE = """
        DELETE FROM {table_name}
        WHERE id IN ({id_list})
    """
    
    # ==================== STATISTICS QUERIES ====================
    
    # System Statistics
    GET_SYSTEM_STATS = """
        SELECT 
            (SELECT COUNT(*) FROM users WHERE status = 'active') as active_users,
            (SELECT COUNT(*) FROM users WHERE created_at >= NOW() - INTERVAL '30 days') as new_users_30d,
            (SELECT COUNT(*) FROM portfolios WHERE status = 'active') as active_portfolios,
            (SELECT COUNT(*) FROM portfolio_transactions WHERE created_at >= NOW() - INTERVAL '7 days') as transactions_7d
    """
    
    GET_DAILY_STATS = """
        SELECT 
            DATE(created_at) as date,
            COUNT(*) as count
        FROM {table_name}
        WHERE created_at >= NOW() - INTERVAL '30 days'
        GROUP BY DATE(created_at)
        ORDER BY date DESC
    """
    
    # ==================== CLEANUP QUERIES ====================
    
    # Data Cleanup
    DELETE_EXPIRED_SESSIONS = """
        DELETE FROM user_sessions 
        WHERE expires_at <= NOW()
    """
    
    DELETE_OLD_AUDIT_LOGS = """
        DELETE FROM audit_logs 
        WHERE created_at <= NOW() - INTERVAL '1 year'
    """
    
    DELETE_OLD_NOTIFICATIONS = """
        DELETE FROM user_notifications 
        WHERE created_at <= NOW() - INTERVAL '6 months' AND read_status = true
    """
    
    # ==================== BACKUP AND RESTORE QUERIES ====================
    
    # Data Export
    EXPORT_TABLE_DATA = """
        SELECT *
        FROM {table_name}
        WHERE {where_condition}
        ORDER BY {order_by}
    """
    
    GET_TABLE_SCHEMA = """
        SELECT column_name, data_type, is_nullable, column_default
        FROM information_schema.columns
        WHERE table_name = %s AND table_schema = 'public'
        ORDER BY ordinal_position
    """
    
    # ==================== UTILITY QUERIES ====================
    
    # Database Utilities
    GET_TABLE_SIZE = """
        SELECT 
            pg_size_pretty(pg_total_relation_size(%s)) as table_size
    """
    
    GET_INDEX_USAGE = """
        SELECT 
            schemaname,
            tablename,
            indexname,
            idx_scan,
            idx_tup_read,
            idx_tup_fetch
        FROM pg_stat_user_indexes
        WHERE tablename = %s
        ORDER BY idx_scan DESC
    """
    
    VACUUM_TABLE = """
        VACUUM ANALYZE {table_name}
    """
    
    # ==================== TEMPORARY DATA QUERIES ====================
    
    # Temporary Data Management
    CREATE_TEMP_TABLE = """
        CREATE TEMP TABLE {temp_table_name} (
            id SERIAL PRIMARY KEY,
            data JSONB,
            created_at TIMESTAMP DEFAULT NOW()
        )
    """
    
    INSERT_TEMP_DATA = """
        INSERT INTO {temp_table_name} (data)
        VALUES (%s)
    """
    
    GET_TEMP_DATA = """
        SELECT id, data, created_at
        FROM {temp_table_name}
        ORDER BY created_at DESC
    """ 