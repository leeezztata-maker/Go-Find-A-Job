from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from . import models, schemas, database

# 初始化数据库表
models.Base.metadata.create_all(bind=database.engine)

app = FastAPI(title="AI Job Tracker API")

@app.post("/applications/", response_model=schemas.ApplicationResponse)
def create_application(app_data: schemas.ApplicationCreate, db: Session = Depends(database.get_db)):
    db_app = models.Application(**app_data.model_dump())
    db.add(db_app)
    db.commit()
    db.refresh(db_app)
    return db_app

@app.get("/applications/")
def list_applications(db: Session = Depends(database.get_db)):
    # 按照拟合度 * 意愿度降序排列（可选逻辑）
    return db.query(models.Application).all()

@app.get("/applications/{app_id}", response_model=schemas.ApplicationResponse)
def get_application(app_id: int, db: Session = Depends(database.get_db)):
    db_app = db.query(models.Application).filter(models.Application.id == app_id).first()
    if not db_app:
        raise HTTPException(status_code=404, detail="记录不存在")
    return db_app