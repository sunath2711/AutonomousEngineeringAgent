from pydantic import BaseModel
from typing import List, Dict

class AgentState(BaseModel):
    goal: str
    plan: List[str] = []
    current_step: int = 0
    observations: List[str] = []
    artifacts: Dict[str, str] = {}
    success: bool = False

#this file defines the state model for the agent, which stores the goal, plan, current step, observations, artifacts, and success status
#this helps to keep track of the agent's progress and decisions throughout its operation