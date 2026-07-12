from sqlalchemy.orm import Session
from models import TeamModel
from schema import TeamCreate, TeamUpdate

def get_all_teams_service(db: Session):
    return db.query(TeamModel).all()

def get_team_by_id_service(db: Session, team_id: int):
    return db.query(TeamModel).filter(TeamModel.id == team_id).first()

def create_team_service(db: Session, request: TeamCreate):
    new_team = TeamModel(
        country_name=request.country_name,
        coach_name=request.coach_name,
        group_name=request.group_name,
        points=request.points
    )
    db.add(new_team)
    db.commit()
    db.refresh(new_team)
    return new_team

def update_team_service(db: Session, team_id: int, request: TeamUpdate):
    team = db.query(TeamModel).filter(TeamModel.id == team_id).first()
    
    if team is not None:
        team.country_name = request.country_name
        team.coach_name = request.coach_name
        team.group_name = request.group_name
        team.points = request.points
        
        db.commit()
        db.refresh(team)
        return team
        
    return None

def delete_team_service(db: Session, team_id: int):
    team = db.query(TeamModel).filter(TeamModel.id == team_id).first()
    
    if team is not None:
        db.delete(team)
        db.commit()
        return True
        
    return False

def search_teams_by_group_service(db: Session, group_name: str):
    search_string = "%" + group_name + "%"
    return db.query(TeamModel).filter(TeamModel.group_name.like(search_string)).all()

def sort_teams_by_points_service(db: Session, sort_type: str):
    if sort_type == "asc":
        return db.query(TeamModel).order_by(TeamModel.points.asc()).all()
    
    return db.query(TeamModel).order_by(TeamModel.points.desc()).all()