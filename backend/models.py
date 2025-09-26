from pydantic import BaseModel
from typing import List, Optional
from sqlalchemy import Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import relationship
from .database import Base

# Pydantic models (for API requests/responses)
class KeywordBase(BaseModel):
    text: str
    volume: Optional[int] = None
    cpc: Optional[float] = None
    difficulty: Optional[float] = None
    intent: Optional[str] = None

class KeywordCreate(KeywordBase):
    pass

class Keyword(KeywordBase):
    id: int
    project_id: int

    class Config:
        orm_mode = True

class ProjectBase(BaseModel):
    name: str

class ProjectCreate(ProjectBase):
    pass

class Project(ProjectBase):
    id: int
    keywords: List[Keyword] = []

    class Config:
        orm_mode = True


# SQLAlchemy models (for database tables)
class ProjectDB(Base):
    __tablename__ = "projects"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)

    keywords = relationship("KeywordDB", back_populates="project")

class KeywordDB(Base):
    __tablename__ = "keywords"

    id = Column(Integer, primary_key=True, index=True)
    text = Column(String, index=True)
    volume = Column(Integer, nullable=True)
    cpc = Column(Float, nullable=True)
    difficulty = Column(Float, nullable=True)
    intent = Column(String, nullable=True)
    project_id = Column(Integer, ForeignKey("projects.id"))

    project = relationship("ProjectDB", back_populates="keywords")