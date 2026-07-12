from sqlalchemy import Column, Integer, String
from database import Base

class TeamModel(Base):
    __tablename__ = "teams"
    
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    country_name = Column(String(100), nullable=False)
    coach_name = Column(String(100), nullable=False)
    group_name = Column(String(50), nullable=False)
    points = Column(Integer, default=0, nullable=False)