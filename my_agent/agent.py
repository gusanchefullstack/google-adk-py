from google.adk.agents.llm_agent import Agent


def get_current_time(citi: str) -> dict:
    """Return the current time in a specified city"""
    return { "status": "success", "city": citi, "time": "10:30 AM"}

root_agent = Agent(
    model='gemini-3.8-flash',
    name='root_agent',
    instruction='Answer user questions to the best of your knowledge',
    description="Tells the current time in a specified city.",
    tools= [get_current_time]
)


