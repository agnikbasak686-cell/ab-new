from typing import Optional

from sqlmodel import Field, SQLModel

class P_table(SQLModel, table= True):
    p_id: Optional[int]= Field(default= None, primary_key= True)
    name: str

class USER(SQLModel, table= True):
    u_id: Optional[int]= Field(default= None, primary_key= True)
    username: str
    email: str
    hashed_password: str