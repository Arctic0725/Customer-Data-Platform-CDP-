from database import Base, SessionLocal, engine
from models import Customer, Order

# 1. 定義重置資料庫的函式
def reset_database():
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)

CUSTOMERS = [
    Customer(_id="C001", _name="王小明", _city="高雄", _level="VIP", _email="ming@example.com", is_active=1),
    Customer(_id="C002", _name="陳美玲", _city="台南", _level="一般", _email="mei@example.com", is_active=1),
    Customer(_id="C003", _name="林志豪", _city="高雄", _level="VIP", _email="hao@example.com", is_active=0),
    Customer(_id="C004", _name="張雅婷", _city="屏東", _level="一般", _email="ting@example.com", is_active=1),
    Customer(_id="C005", _name="黃志明", _city="台中", _level="一般", _email="huang@example.com", is_active=1),
]

ORDERS = [
    Order(_id="O001", _customer_id="C001", _product_category="冷凍食品", _amount=12800, _date="2026-01-05", _status="完成"),
    Order(_id="O002", _customer_id="C002", _product_category="調理包", _amount=3200, _date="2026-01-07", _status="完成"),
    Order(_id="O003", _customer_id="C003", _product_category="冷凍食品", _amount=8900, _date="2026-01-09", _status="完成"),
    Order(_id="O004", _customer_id="C004", _product_category="飲品", _amount=5600, _date="2026-01-12", _status="取消"),
    Order(_id="O005", _customer_id="C001", _product_category="調理包", _amount=4200, _date="2026-01-18", _status="完成"),
    Order(_id="O006", _customer_id="C003", _product_category="冷凍食品", _amount=11200, _date="2026-02-10", _status="完成"),
    Order(_id="O007", _customer_id="C005", _product_category="飲品", _amount=2500, _date="2026-02-15", _status="完成"),
]

# 4. 定義寫入資料庫的函式
def seed_database(reset:bool = True) -> None:
    # 執行前先重置資料庫，確保狀態乾淨
    if reset:
        reset_database() 
        
    session = SessionLocal()
    
    try:
        for customer in CUSTOMERS:
            session.merge(customer)
        for order in ORDERS:
            session.merge(order)
        session.commit()
    finally:
        session.close()

if __name__ == "__main__":
    seed_database()
    print("資料庫初始化成功")