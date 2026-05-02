from fastapi import FastAPI
from schemas import ActivityEvent
from producer import send_event

app=FastAPI()

@app.get("/")
def health():
    return {"status":"ok"}

@app.post("/activity")
def create_activity(event: ActivityEvent):
            send_event(event.dict())
            return {"message":"event sent"}
