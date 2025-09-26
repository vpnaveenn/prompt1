from fastapi import Depends, FastAPI, HTTPException
from sqlalchemy.orm import Session
from typing import List

from . import crud, models
from .database import SessionLocal, engine

models.Base.metadata.create_all(bind=engine)

app = FastAPI()


# Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.post("/projects/", response_model=models.Project)
def create_project(project: models.ProjectCreate, db: Session = Depends(get_db)):
    return crud.create_project(db=db, project=project)


@app.get("/projects/", response_model=List[models.Project])
def read_projects(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    projects = crud.get_projects(db, skip=skip, limit=limit)
    return projects


@app.get("/projects/{project_id}", response_model=models.Project)
def read_project(project_id: int, db: Session = Depends(get_db)):
    db_project = crud.get_project(db, project_id=project_id)
    if db_project is None:
        raise HTTPException(status_code=404, detail="Project not found")
    return db_project


@app.post("/projects/{project_id}/keywords/", response_model=models.Keyword)
def create_keyword_for_project(
    project_id: int, keyword: models.KeywordCreate, db: Session = Depends(get_db)
):
    return crud.create_project_keyword(db=db, keyword=keyword, project_id=project_id)


@app.get("/keywords/", response_model=List[models.Keyword])
def read_keywords(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    keywords = crud.get_keywords(db, skip=skip, limit=limit)
    return keywords