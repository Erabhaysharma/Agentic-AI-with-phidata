from phi.agent import Agent
from phi.model.groq import Groq
from phi.tools.yfinance import YFinanceTools
from phi.tools.duckduckgo import DuckDuckGo
from phi.playground import Playground, serve_playground_app
from phi.storage.agent.sqlite import SqlAgentStorage

from dotenv import load_dotenv
import os
import phi
load_dotenv()
phi.api=os.getenv("PHI_API_KEY")
#websearch agent
websearch_agent=Agent(
    name="web Search agent",
    role="search the web for the information",
    model=Groq(id="llama-3.3-70b-versatile"),
    tools=[DuckDuckGo(search=True)],
    storage=SqlAgentStorage(table_name="web_agent", db_file="agents.db"),
    add_chat_history_to_messages=True,
    instructions=["always include sourece"],
    show_tool_calls=True,
    markdown=True,)
##finace agent
finace_agent=Agent(
    name="Finace Agent",
    role="get finacial data",
    model=Groq(id="llama-3.3-70b-versatile"),
    tools=[
        YFinanceTools(
            stock_price=True,
            analyst_recommendations=True,
            company_info=True,
            company_news=True
        )],
    storage=SqlAgentStorage(table_name="finance_agent",db_file="agents.db"),
    add_chat_history_to_messages=True,
    instructions=["Use tables to display data"],
    show_tool_calls=True,
    markdown=True,)

app=Playground(agents=[finace_agent,websearch_agent]).get_app()

if __name__ == "__main__":
    serve_playground_app("playground:app", reload=True)
