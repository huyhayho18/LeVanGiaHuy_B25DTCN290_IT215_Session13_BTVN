from models import TeamModel
from schemas import TeamCreate, TeamUpdate
from sqlalchemy.orm import Session

def display_run_api():
    return {
        "message": "API đang chạy"
    }

def s_display_team(db: Session):
    return db.query(TeamModel).all()

def s_display_team_detail(team_id,db: Session):
    team = db.query(TeamModel).filter(TeamModel.id == team_id).first()
    if team is None:
        return 1
    return team

def s_add_team(team: TeamCreate,db:Session):
    new_team = TeamModel(
        country_name = team.country_name,
        coach_name = team.coach_name,
        group_name = team.group_name,
        points = team.points
    )

    db.add(new_team)
    db.commit()
    db.refresh(new_team)

    return new_team

def s_update_team(update_team: TeamUpdate,team_id,db: Session):
    team = db.query(TeamModel).filter(TeamModel.id == team_id).first()
    if team is None:
        return 1
    team.country_name = update_team.country_name,
    team.coach_name = update_team.coach_name,
    team.group_name = update_team.group_name,
    team.points = update_team.points

    db.commit()
    db.refresh(team)

    return team


def s_delete_team(team_id,db: Session):
    team = db.query(TeamModel).filter(TeamModel.id == team_id).first()
    if team is None:
        return 1
    db.delete(team)
    db.commit()

    return team
    