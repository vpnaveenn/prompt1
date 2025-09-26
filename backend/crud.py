from sqlalchemy.orm import Session
from . import models

def get_project(db: Session, project_id: int):
    return db.query(models.ProjectDB).filter(models.ProjectDB.id == project_id).first()

def get_projects(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.ProjectDB).offset(skip).limit(limit).all()

def create_project(db: Session, project: models.ProjectCreate):
    db_project = models.ProjectDB(name=project.name)
    db.add(db_project)
    db.commit()
    db.refresh(db_project)
    return db_project

def get_keywords(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.KeywordDB).offset(skip).limit(limit).all()

def create_project_keyword(db: Session, keyword: models.KeywordCreate, project_id: int):
    db_keyword = models.KeywordDB(**keyword.dict(), project_id=project_id)
    db.add(db_keyword)
    db.commit()
    db.refresh(db_keyword)
    return db_keyword