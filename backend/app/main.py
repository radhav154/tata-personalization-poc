from fastapi import FastAPI, BackgroundTasks
from pydantic import BaseModel
from app.events import ingest_event
from app.personalization import score_event
from app.rules_engine import evaluate_rules
from app.crm import push_to_crm

app = FastAPI(title="Tata Personalization PoC")

class EventIn(BaseModel):
    event_name: str
    ts: str
    url: str
    user_agent: str
    payload: dict = {}

@app.post("/api/events")
async def receive_event(event: EventIn, background_tasks: BackgroundTasks):
    eid = ingest_event(event.dict())
    background_tasks.add_task(score_and_maybe_trigger, eid)
    return {"status":"ok", "event_id": eid}

def score_and_maybe_trigger(event_id):
    result = score_event(event_id)
    cta = evaluate_rules(event_id, result)
    if cta and cta.get("send_to_crm"):
        push_to_crm(cta.get("lead_payload", {"source":"web_cta"}))
    return
