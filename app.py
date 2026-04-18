from agent.graph_agent import run_agent

print(" LangGraph AI Agent Ready!")

while True:
    user = input("You: ")

    if user.lower() == "exit":
        break

    response = run_agent(user)
    print("AI:", response)