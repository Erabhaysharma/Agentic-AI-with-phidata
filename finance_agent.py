from phi.agent import Agent
from phi.model.groq import Groq
from phi.tools.yfinance import YFinanceTools
from phi.tools.duckduckgo import DuckDuckGo

#websearch agent
websearch_agent=Agent(
    name="web Search agent",
    role="search the web for the information",
    model=Groq(id="llama-3.3-70b-versatile"),
    tools=[DuckDuckGo(search=True)],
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
    instructions=["Use tables to display data"],
    show_tool_calls=True,
    markdown=True,)




multi_ai_agent=Agent(
    model=Groq(id="llama-3.3-70b-versatile"),
    team=[websearch_agent,finace_agent],

    instructions=["always include source","use table to display data"],
    show_tool_calls=True,
    markdown=True,
)

multi_ai_agent.print_response("Summarize analyst recommendations for Tesla and share the latest news from tesla")
