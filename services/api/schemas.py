from pydantic import BaseModel

class ActivityEvent(BaseModel):
    activity: str
    duration: int
