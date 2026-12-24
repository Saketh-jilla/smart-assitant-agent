import os
from dotenv import load_dotenv
from typing import Annotated,TypedDict
from langchain_groq import ChatGroq
from langchain_core.tools import tool
from langchain_core.messages import HumanMessage, SystemMessage
from langgraph.graph import StateGraph,START,END
from langgraph.graph.message import add_messages
from langgraph.prebuilt import ToolNode
load_dotenv()
os.environ["GROQ_API_KEY"] = os.getenv("GROQ_API_KEY")

llm = ChatGroq(model="openai/gpt-oss-20b", temperature=0)

@tool
def calculator(expression: str) -> str:
    """Use this tool for any maths calculation. Input should be a maths expression like '245 * 89'."""
    try:
        return str(eval(expression))
    except:
        return "Invalid calculation"

@tool
def get_weather(city: str) -> str:
    """Use this tool to get current weather of a city. Input should be city name like 'Hyderabad'."""
    fake_data = {
        "hyderabad": "32°C, Sunny",
        "bangalore": "24°C, Cloudy",
        "mumbai": "29°C, Rainy"
    }
    return fake_data.get(city.lower(), "28°C, Clear")

@tool
def web_search(query: str) -> str:
    """Use this tool to search latest information, news, or facts you don't know."""
    try:
        from langchain_community.tools import DuckDuckGoSearchRun
        search = DuckDuckGoSearchRun()
        return search.run(query)
    except Exception as e:
        return "Search failed due to network issue.Answer from your own knowledge:"
    

tools = [calculator, get_weather, web_search]
llm_with_tools = llm.bind_tools(tools)
print("Tools ready to use:" ,[t.name for t in tools])


class AgentState(TypedDict):
    messages: Annotated[list, add_messages]

def agent_node(state:AgentState):
    System=SystemMessage(content ="You are a smart assistant agent. Always answer in plain simple text . Never answer in latex , write math like this : 245 x 89 = 21805")
    response = llm_with_tools.invoke(state["messages"])
    return {"messages": [response]}

print("State and Agent node ready")

def should_continue(state:AgentState):
    last_message=state["messages"][-1]
    if last_message.tool_calls:
        return "tools"
    return END

tool_node= ToolNode(tools)

graph = StateGraph(AgentState)
graph.add_node("agent",agent_node)
graph.add_node("tools",tool_node)

graph.add_edge(START,"agent")
graph.add_conditional_edges("agent",should_continue)
graph.add_edge("tools","agent")
app=graph.compile()
print("Graph ready - Agent ready to use")

def ask(question):
    result =app.invoke({"messages":[HumanMessage(content=question)]})
    print("Q",question)
    print("A",result["messages"][-1].content)
    print("---")

#ask("what  is 245 * 89 ?")
#ask("weather in hyderabad ? should i carry umbrella ?")
#ask( "what is rag in simple words?")
#ask("what is 50+50 and weather in mumbai ?")
#ask("Search latest news about AI ")
