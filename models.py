from sqlalchemy import Integer, String, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from typing import List # 如果使用的是 Python 3.9 以上，也可以直接用 list

from database import Base

class Customer(Base): #class Customer 繼承 class Base
    __tablename__ = "customers"
    
    _id : Mapped[str] = mapped_column(String, primary_key= True)
    _name : Mapped[str] = mapped_column(String, nullable= False)
    _city : Mapped[str] = mapped_column(String, nullable= False)
    _level : Mapped[str] = mapped_column(String, nullable= False)
    _email : Mapped[str] = mapped_column(String, nullable= False)
    is_active : Mapped[int] = mapped_column(Integer, nullable= False, default=1)
    
    # 【新增這行】與 Order 模型建立雙向關聯
    orders: Mapped[List["Order"]] = relationship(back_populates="_customer")
    
    def __repr__(self):
        return super().__repr__()
    

class Order(Base):
    __tablename__ = "orders"
    
    _id : Mapped[str] = mapped_column(String, primary_key= True)
    _customer_id  = mapped_column(ForeignKey("customers._id"))
    _product_category : Mapped[str] = mapped_column(String, nullable= False)
    _amount : Mapped[int] = mapped_column(Integer, nullable= False)
    _date : Mapped[str] = mapped_column(String, nullable= False)
    _status : Mapped[str] = mapped_column(String, nullable= False)
    
    # 這裡的 back_populates 必須與 Customer 模型中的屬性名稱完全一致
    _customer : Mapped["Customer"] = relationship(back_populates="orders")