from models import Order

def get_orders_by_customer_id(session,customer_id: str):
    return (
        session.query(Order)
        .filter(Order._customer_id == customer_id)
        .order_by(Order._date)
        .all()
    )

def get_completed_orders(session):
    return (
        session.query(Order)
        .filter(Order._status == "完成")
        .order_by(Order._date)
        .all()
    )