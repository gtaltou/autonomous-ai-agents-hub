from pydantic import BaseModel


class AgentResponse(BaseModel):
    success: bool
    message: str