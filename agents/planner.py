from core.llm import call_llm
from core.state import AgentState

def plan(state: AgentState) -> AgentState:
    prompt = f"""
You are a planning agent.

Goal:
{state.goal}

Break this into clear, executable engineering steps.
Return ONLY a numbered list.
"""

    response = call_llm([
        {"role": "system", "content": "You are an expert software architect."},
        {"role": "user", "content": prompt}
    ])

    steps = [line.strip() for line in response.split("\n") if line.strip()]
    state.plan = steps
    state.current_step = 0
    return state
