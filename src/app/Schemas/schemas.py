from sqlmodel import SQLModel

class P_table(SQLModel):
    p_id: int
    name: str

class USER_READ(SQLModel):
    u_id: int
    username: str
    email: str
    hashed_password: str

class USER_CREATE(SQLModel):
    username: str
    email: str
    hashed_password: str

class USER_LOGIN(SQLModel):
    email: str
    hashed_password: str