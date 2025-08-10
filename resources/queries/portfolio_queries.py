"""
Database queries for portfolio functionality
Contains all SQL queries related to investment portfolios, assets, and transactions
"""


class PortfolioQueries:
    """Portfolio-related database queries"""
    
    # ==================== PORTFOLIO MANAGEMENT QUERIES ====================
    
    # Portfolio Creation and Retrieval
    GET_USER_PORTFOLIO = """
        SELECT id, user_id, name, description, total_value, total_invested, 
               total_returns, return_percentage, status, created_at, updated_at
        FROM portfolios 
        WHERE user_id = %s AND status = 'active'
    """
    
    GET_PORTFOLIO_BY_ID = """
        SELECT id, user_id, name, description, total_value, total_invested, 
               total_returns, return_percentage, status, created_at, updated_at
        FROM portfolios 
        WHERE id = %s
    """
    
    CREATE_PORTFOLIO = """
        INSERT INTO portfolios (user_id, name, description, total_value, total_invested, 
                               total_returns, return_percentage, status, created_at)
        VALUES (%s, %s, %s, 0, 0, 0, 0, 'active', NOW())
        RETURNING id
    """
    
    UPDATE_PORTFOLIO_VALUES = """
        UPDATE portfolios 
        SET total_value = %s, total_invested = %s, total_returns = %s, 
            return_percentage = %s, updated_at = NOW()
        WHERE id = %s
    """
    
    DELETE_PORTFOLIO = """
        UPDATE portfolios 
        SET status = 'deleted', updated_at = NOW()
        WHERE id = %s
    """
    
    # ==================== ASSET MANAGEMENT QUERIES ====================
    
    # Asset Creation and Retrieval
    GET_PORTFOLIO_ASSETS = """
        SELECT id, portfolio_id, asset_type, asset_name, quantity, 
               invested_amount, current_value, returns, return_percentage, 
               purchase_date, status, created_at
        FROM portfolio_assets 
        WHERE portfolio_id = %s AND status = 'active'
        ORDER BY created_at DESC
    """
    
    GET_ASSET_BY_ID = """
        SELECT id, portfolio_id, asset_type, asset_name, quantity, 
               invested_amount, current_value, returns, return_percentage, 
               purchase_date, status, created_at
        FROM portfolio_assets 
        WHERE id = %s
    """
    
    ADD_ASSET_TO_PORTFOLIO = """
        INSERT INTO portfolio_assets (portfolio_id, asset_type, asset_name, quantity, 
                                     invested_amount, current_value, returns, 
                                     return_percentage, purchase_date, status, created_at)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, 'active', NOW())
        RETURNING id
    """
    
    UPDATE_ASSET_VALUES = """
        UPDATE portfolio_assets 
        SET current_value = %s, returns = %s, return_percentage = %s, updated_at = NOW()
        WHERE id = %s
    """
    
    REMOVE_ASSET_FROM_PORTFOLIO = """
        UPDATE portfolio_assets 
        SET status = 'sold', updated_at = NOW()
        WHERE id = %s
    """
    
    # ==================== TRANSACTION QUERIES ====================
    
    # Buy/Sell Transactions
    GET_PORTFOLIO_TRANSACTIONS = """
        SELECT id, portfolio_id, asset_id, transaction_type, quantity, 
               amount, transaction_date, status, created_at
        FROM portfolio_transactions 
        WHERE portfolio_id = %s
        ORDER BY transaction_date DESC
    """
    
    CREATE_TRANSACTION = """
        INSERT INTO portfolio_transactions (portfolio_id, asset_id, transaction_type, 
                                           quantity, amount, transaction_date, status, created_at)
        VALUES (%s, %s, %s, %s, %s, %s, 'completed', NOW())
        RETURNING id
    """
    
    GET_TRANSACTIONS_BY_DATE_RANGE = """
        SELECT id, portfolio_id, asset_id, transaction_type, quantity, 
               amount, transaction_date, status
        FROM portfolio_transactions 
        WHERE portfolio_id = %s AND transaction_date BETWEEN %s AND %s
        ORDER BY transaction_date DESC
    """
    
    # ==================== PERFORMANCE QUERIES ====================
    
    # Portfolio Performance
    GET_PORTFOLIO_PERFORMANCE = """
        SELECT 
            DATE_TRUNC('month', transaction_date) as month,
            SUM(CASE WHEN transaction_type = 'buy' THEN amount ELSE 0 END) as total_invested,
            SUM(CASE WHEN transaction_type = 'sell' THEN amount ELSE 0 END) as total_sold,
            COUNT(*) as transaction_count
        FROM portfolio_transactions 
        WHERE portfolio_id = %s
        GROUP BY DATE_TRUNC('month', transaction_date)
        ORDER BY month DESC
    """
    
    GET_ASSET_PERFORMANCE = """
        SELECT 
            asset_type,
            asset_name,
            SUM(invested_amount) as total_invested,
            SUM(current_value) as total_current_value,
            SUM(returns) as total_returns,
            AVG(return_percentage) as avg_return_percentage
        FROM portfolio_assets 
        WHERE portfolio_id = %s AND status = 'active'
        GROUP BY asset_type, asset_name
        ORDER BY total_returns DESC
    """
    
    # ==================== ANALYTICS QUERIES ====================
    
    # Portfolio Analytics
    GET_PORTFOLIO_DIVERSIFICATION = """
        SELECT 
            asset_type,
            COUNT(*) as asset_count,
            SUM(invested_amount) as total_invested,
            SUM(current_value) as total_current_value,
            (SUM(current_value) / (SELECT total_value FROM portfolios WHERE id = %s)) * 100 as allocation_percentage
        FROM portfolio_assets 
        WHERE portfolio_id = %s AND status = 'active'
        GROUP BY asset_type
        ORDER BY total_current_value DESC
    """
    
    GET_RISK_METRICS = """
        SELECT 
            AVG(return_percentage) as avg_return,
            STDDEV(return_percentage) as return_volatility,
            MIN(return_percentage) as min_return,
            MAX(return_percentage) as max_return
        FROM portfolio_assets 
        WHERE portfolio_id = %s AND status = 'active'
    """
    
    # ==================== REPORTING QUERIES ====================
    
    # Portfolio Reports
    GET_MONTHLY_RETURNS = """
        SELECT 
            DATE_TRUNC('month', created_at) as month,
            SUM(returns) as monthly_returns,
            AVG(return_percentage) as avg_return_percentage
        FROM portfolio_assets 
        WHERE portfolio_id = %s AND status = 'active'
        GROUP BY DATE_TRUNC('month', created_at)
        ORDER BY month DESC
    """
    
    GET_YEAR_TO_DATE_PERFORMANCE = """
        SELECT 
            SUM(invested_amount) as ytd_invested,
            SUM(current_value) as ytd_current_value,
            SUM(returns) as ytd_returns,
            AVG(return_percentage) as ytd_avg_return
        FROM portfolio_assets 
        WHERE portfolio_id = %s 
        AND status = 'active'
        AND created_at >= DATE_TRUNC('year', NOW())
    """
    
    # ==================== WATCHLIST QUERIES ====================
    
    # Watchlist Management
    GET_USER_WATCHLIST = """
        SELECT id, user_id, asset_name, asset_type, target_price, 
               current_price, alert_threshold, created_at
        FROM watchlist 
        WHERE user_id = %s
        ORDER BY created_at DESC
    """
    
    ADD_TO_WATCHLIST = """
        INSERT INTO watchlist (user_id, asset_name, asset_type, target_price, 
                              current_price, alert_threshold, created_at)
        VALUES (%s, %s, %s, %s, %s, %s, NOW())
        RETURNING id
    """
    
    REMOVE_FROM_WATCHLIST = """
        DELETE FROM watchlist 
        WHERE id = %s AND user_id = %s
    """
    
    UPDATE_WATCHLIST_ITEM = """
        UPDATE watchlist 
        SET target_price = %s, current_price = %s, alert_threshold = %s, updated_at = NOW()
        WHERE id = %s AND user_id = %s
    """ 