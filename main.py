from database import SessionLocal
from customer_respository import *
from order_respository import *
from report_service import *

def show_menu() -> None:
    print("\n客戶資料管理平台")
    print("1. 查詢所有客戶")
    print("2. 查詢單一客戶")
    print("3. 查詢城市客戶")
    print("4. 查詢客戶訂單")
    print("5. 更新客戶等級")
    print("6. 顯示城市營收")
    print("7. 顯示客戶營收排行")
    print("8. 匯出報表")
    print("9. 新增客戶")
    print("0. 離開")
    
def main():
    session = SessionLocal()
    
    try:
        while True:
            show_menu()
            
            choice = input("請選擇功能:").strip()
            
            match choice:
                case "0":
                    print("系統已結束")
                    break
                case "1":
                    customers = get_all_customers(session)
                    print("|id|name|city|level|")
                    for customer in customers:
                        print(customer._id,customer._name,customer._city,customer._level) 
                    
                case "2":
                    customer_id = input("請輸入客戶 ID:").strip()
                    customer = get_customers_by_id(session,customer_id)
                    print(customer._id,customer._name,customer._city,customer._level,customer._email) if customer is not None else print("查無此用戶")
                    
                case "3":
                    city = input("請輸入城市:").strip()
                    customers = get_customers_by_city(session,city)
                    if customers is None :
                        print("查無此城市用戶")
                    else:
                        for customer in customers:
                            print(customer._id,customer._name,customer._city,customer._level,customer._email) 
                    
                case "4":
                    customer_id = input("請輸入客戶 ID:").strip()
                    orders = get_orders_by_customer_id(session,customer_id)
                    if customers is None :
                        print("查無此用戶訂單")
                    else:
                        for order in orders:
                            print(order._id,order._product_category,order._amount,order._status) 
                    
                case "5":
                    customer_id = input("請輸入客戶 ID:").strip()
                    new_level = input("請輸入新的客戶等級:").strip()
                    success = update_customer_level(session,customer_id,new_level)
                    
                    print("客戶等級更新完成") if success else print("查無此用戶，無法更新")
                        
                case "6":
                    print(get_city_revenue_report())
                case "7":
                    print(get_customer_revenue_report())
                case "8":
                    result = export_reports()
                    print("報表已輸出\n",result)
                case "9":
                    id = input("請輸入客戶 ID:").strip()
                    name = input("請輸入客戶名稱:").strip()
                    city = input("請輸入城市:").strip()
                    level = input("請輸入客戶等級:").strip()
                    email = input("請輸入客戶 Email:").strip()
                    success = add_customers(session,id,name,city,level,email)
                    print("新增完成" if success else "ID 已存在，無法新增")
                case _:
                    print("錯誤輸入請確認是否輸入為\"0-9\"")
                    break
        
    finally:
        session.close()
    
    
    
if __name__ == "__main__":
    main()