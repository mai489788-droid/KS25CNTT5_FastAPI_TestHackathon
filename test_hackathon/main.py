from fastapi import FastAPI, Depends, Response
from sqlalchemy.orm import Session
from database import engine, Base, get_db
from schema import TeamCreate, TeamUpdate
import use_service

Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.get("/")
def check_health():
    return {"message": "API đang chạy"}

@app.get("/teams")
def get_all_teams(response: Response, db: Session = Depends(get_db)):
    list_teams = use_service.get_all_teams_service(db)
    response.status_code = 200
    return list_teams

@app.get("/teams/search")
def search_teams_by_group(response: Response, group_name: str, db: Session = Depends(get_db)):
    list_teams = use_service.search_teams_by_group_service(db, group_name)
    response.status_code = 200
    return list_teams

@app.get("/teams/sort")
def sort_teams_by_points(response: Response, sort_type: str = "desc", db: Session = Depends(get_db)):
    list_teams = use_service.sort_teams_by_points_service(db, sort_type)
    response.status_code = 200
    return list_teams

@app.get("/teams/{team_id}")
def get_team_detail(response: Response, team_id: int, db: Session = Depends(get_db)):
    team = use_service.get_team_by_id_service(db, team_id)
    
    if team is None:
        response.status_code = 404
        return {"message": "Team not found"}
        
    response.status_code = 200
    return team

@app.post("/teams")
def create_new_team(response: Response, team_data: TeamCreate, db: Session = Depends(get_db)):
    new_team = use_service.create_team_service(db, team_data)
    response.status_code = 201
    return new_team

@app.put("/teams/{team_id}")
def update_existing_team(response: Response, team_id: int, team_data: TeamUpdate, db: Session = Depends(get_db)):
    updated_team = use_service.update_team_service(db, team_id, team_data)
    
    if updated_team is None:
        response.status_code = 404
        return {"message": "Team not found"}
        
    response.status_code = 200
    return updated_team

@app.delete("/teams/{team_id}")
def delete_existing_team(response: Response, team_id: int, db: Session = Depends(get_db)):
    is_deleted = use_service.delete_team_service(db, team_id)
    
    if is_deleted == False:
        response.status_code = 404
        return {"message": "Team not found"}
        
    response.status_code = 200
    return {"message": "Xóa đội tuyển thành công"}