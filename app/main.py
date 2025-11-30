from fastapi import FastAPI
from pydantic import BaseModel
from agents.matching import MatchingAgent
from agents.scheduling import SchedulingAgent
from db.database import Database

app = FastAPI(title="MedhaMitra API")

db = Database()
matching_agent = MatchingAgent(db)
scheduling_agent = SchedulingAgent(db)

class Profile(BaseModel):
    user_id: int
    teach_skills: dict
    learn_skills: dict
    availability: dict

@app.post("/profile/update")
def update_profile(data: Profile):
    db.update_profile(data.user_id, data.dict())
    return {"status": "updated"}

@app.get("/match/{user_id}")
def get_matches(user_id: int):
    matches = matching_agent.find_matches(user_id)
    return {"matches": matches}

@app.post("/schedule")
def schedule(req: dict):
    result = scheduling_agent.schedule(req)
    return result
