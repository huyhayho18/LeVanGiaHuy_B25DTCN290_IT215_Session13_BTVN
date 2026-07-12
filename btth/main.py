from database import *
from models import *
from schemas import *
from UserService import *

from fastapi import FastAPI,status,HTTPException,Depends

Base.metadata.create_all(bind=engine)

app = FastAPI()


@app.get("/")
def run_api():
    return display_run_api() 

@app.get("/teams",response_model=list[TeamResponse],status_code=status.HTTP_200_OK)
def display_team(db: Session = Depends(get_db)):
    return s_display_team(db)

@app.get("/teams/{team_id}",response_model=TeamResponse,status_code=status.HTTP_200_OK)
def display_team_detail(team_id: int, db: Session = Depends(get_db)):
    team = s_display_team_detail(team_id,db)
    if team == 1:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Không tìm thấy đội"
        )
    return team

@app.post("/teams",response_model=TeamResponse,status_code=status.HTTP_201_CREATED)
def add_team(team: TeamCreate,db: Session = Depends(get_db)):
    return s_add_team(team,db)

@app.put("/teams/{team_id}",response_model=TeamResponse,status_code=status.HTTP_202_ACCEPTED)
def update_team(team_id: int,team: TeamUpdate,db: Session = Depends(get_db)):
    team = s_update_team(team,team_id,db)
    if team == 1:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Không tìm thấy đội"
        )
    return {
        "message": "Đã cập nhật thành công",
        "data": team
    }

@app.delete("/teams/{team_id}",status_code=status.HTTP_200_OK)
def delete_team(team_id: int,db: Session = Depends(get_db)):
    team = s_delete_team(team_id,db)
    if team == 1:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Không tìm thấy đội"
        )
    return {
        "message": "Đã xóa thành công",
        "data": team
    }