from fastapi import FastAPI, Depends, HTTPException, status
from database import get_db
from sqlalchemy.orm import Session
from sqlalchemy import text
from pydantic import BaseModel
from inventories_services import create_inventories_services

app = FastAPI()
class CreateInventories(BaseModel):
    id : int
    warehouse_code: str
    location: str

@app.get("/test_connection")
def get_connect_db(db: Session = Depends(get_db)):
    try:
        db.execute(text('SELECT 1'))
        return {
            "message": "success"
        }
    except Exception as e:
        raise HTTPException(
            status_code = status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail = f"Lỗi kết nối cơ sở dữ liệu: {str(e)}"
        )
    
@app.post("/inventories", status_code= status.HTTP_201_CREATED)
def create_inventor(new_invent: CreateInventories,db: Session = Depends(get_db)):
    response = create_inventories_services(db, new_invent.warehouse_code, new_invent.location)
    return {
        "message": "Success!",
        "data": response
    }