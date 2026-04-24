```python
import uvicorn
from fastapi import FastAPI, Depends
from pydantic import BaseModel
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from typing import List

app = FastAPI()

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")

SQLALCHEMY_DATABASE_URL = "postgresql://user:password@localhost/db"

engine = create_engine(SQLALCHEMY_DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

class Employee(BaseModel):
    id: int
    name: str
    role: str

class EmployeeDB(Base):
    __tablename__ = "employees"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    role = Column(String)

employees = [
    Employee(id=1, name="John Doe", role="Developer"),
    Employee(id=2, name="Jane Doe", role="Manager"),
]

@app.get("/health")
async def health():
    return {"status": "ok"}

@app.get("/employees")
async def get_employees():
    db = SessionLocal()
    try:
        return db.query(EmployeeDB).all()
    finally:
        db.close()

@app.post("/token")
async def login_for_access_token(form_data: OAuth2PasswordRequestForm = Depends()):
    # implement login logic here
    return {"access_token": "fake-access-token", "token_type": "bearer"}

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
```