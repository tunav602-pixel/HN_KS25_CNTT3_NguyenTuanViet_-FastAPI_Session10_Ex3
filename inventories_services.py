from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from models import ClassModel
from fastapi import HTTPException, status

def create_inventories_services(db: Session, warehouse_code: str, location: str):
    # Xét mã trùng
    existing_inventory = db.query(ClassModel).filter(ClassModel.warehouse_code == warehouse_code).first()

    if existing_inventory:
        raise HTTPException(
            status_code = status.HTTP_409_CONFLICT,
            detail= "Mã kho đã tồn tại trong hệ thống vui lòng xem lại"
        )
    
    new_inventor = ClassModel(
        warehouse_code = warehouse_code,
        location = location
    )
    try:
        db.add(new_inventor)
        db.commit()
        db.refresh(new_inventor)
        return new_inventor
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code = status.HTTP_400_BAD_REQUEST,
            detail="Mã kho vận đã tồn tại trên hệ thống, không thể tạo trùng"
        )