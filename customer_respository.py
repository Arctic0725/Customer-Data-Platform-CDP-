from models import Customer

def get_all_customers(session):
    return session.query(Customer).order_by(Customer._id).all()

def get_customers_by_id(session, customer_id: str):
    return (
        session.query(Customer).filter(Customer._id == customer_id).first()
    )

def get_customers_by_city(session, customer_city: str):
    return (
        session.query(Customer).filter(Customer._city == customer_city).all()
    )

def get_customers_by_(session, mode: str, key: str | float | int | bool):
    try:
        match mode:
            case "id":
                if isinstance(key, str):
                    return (
                        session.query(Customer).filter(Customer._id == key).first()
                    )
                else:
                    print(f"[ERROR] {key} 使用到錯誤資料類別，請確認是否使用 \"str\" 資料類別")
                    return None
                
            case "city":
                if isinstance(key, str):
                    return (
                        session.query(Customer).filter(Customer._city == key).all()
                    )
                else:
                    print(f"[ERROR] {key} 使用到錯誤資料類別，請確認是否使用 \"str\" 資料類別")
                    return None
                    
            case _:  # 修正：使用 _ 作為 match...case 的預設捕捉
                return None
                
    # 修正：捕捉多個例外必須使用 Tuple
    except (ValueError, NameError, KeyError) as ERROR:
        print(f"[ERROR] {ERROR} ")
        return None

def add_customers(session,
                  customer_id: str,
                  customer_name: str,
                  customer_city: str, 
                  customer_level: str,
                  customer_email: str, 
                  is_active: int = 1) -> bool:
                  
    # 修正：如果客戶已存在 (is not None)，則拒絕新增並回傳 False
    if get_customers_by_id(session, customer_id) is not None: 
        return False
    else:
        session.add(
            Customer(
                _id=customer_id,
                _name=customer_name,
                _city=customer_city,
                _level=customer_level,
                _email=customer_email,
                is_active=is_active,
            )
        )
        session.commit()
        return True

def update_customer_level(session, customer_id: str, new_level: str) -> bool:
    # 優化：只查詢一次資料庫
    customer = get_customers_by_id(session, customer_id) 
    
    if customer is None: 
        return False
        
    # 修正：確保屬性名稱與 Model 定義及 add_customers 一致 (_level)
    customer._level = new_level
    session.commit()
    return True