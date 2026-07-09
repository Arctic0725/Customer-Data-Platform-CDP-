from pathlib import Path
import pandas as pd
from sqlalchemy import text
from database import BASE_DIR, engine

OUTPUT_DIR = BASE_DIR / "output"
OUTPUT_DIR.mkdir(exist_ok=True)

def get_city_revenue_report() -> pd.DataFrame:
    # 根據 models.py，將 orders 相關欄位修正為 _amount, _id, _status, _customer_id
    query = text("""
                SELECT customers._city AS city, 
                SUM(orders._amount) AS total_revenue,  
                COUNT(orders._id) AS order_count
                FROM orders 
                JOIN customers ON orders._customer_id = customers._id
                WHERE orders._status = '完成' 
                GROUP BY customers._city 
                ORDER BY total_revenue DESC
                """)
    return pd.read_sql(query, engine)

def get_customer_revenue_report() -> pd.DataFrame:
    query = text("""
                SELECT 
                    customers._id, 
                    customers._name,
                    customers._city,
                    customers._level,
                    SUM(orders._amount) AS total_revenue  
                FROM orders 
                JOIN customers ON orders._customer_id = customers._id
                WHERE orders._status = '完成' 
                GROUP BY customers._id, customers._name, customers._city, customers._level
                ORDER BY total_revenue DESC
                """)
    return pd.read_sql(query, engine)

def export_reports() -> dict[str, str]:
    city_report_Path = OUTPUT_DIR / "city_revenue_report.csv"
    customer_report_Path = OUTPUT_DIR / "customer_revenue_report.csv"
    
    # 記得加上 () 來正確呼叫函式並取得 DataFrame
    get_city_revenue_report().to_csv(city_report_Path, index=False, encoding="utf-8-sig")
    get_customer_revenue_report().to_csv(customer_report_Path, index=False, encoding="utf-8-sig")
    
    return {
        "city_report": str(city_report_Path),
        "customer_report": str(customer_report_Path),
    }