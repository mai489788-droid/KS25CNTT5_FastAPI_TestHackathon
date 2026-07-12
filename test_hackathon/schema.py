from pydantic import BaseModel

class TeamCreate(BaseModel):
    country_name: str
    coach_name: str
    group_name: str
    points: int

class TeamUpdate(BaseModel):
    country_name: str
    coach_name: str
    group_name: str
    points: int