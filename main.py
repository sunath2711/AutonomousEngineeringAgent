from agents.planner import plan
from core.state import AgentState

def main():
    goal = input("Enter engineering goal: ")
    state = AgentState(goal=goal)

    state = plan(state)

    print("\nGenerated Plan:")
    for step in state.plan:
        print("-", step)

if __name__ == "__main__":
    main()
