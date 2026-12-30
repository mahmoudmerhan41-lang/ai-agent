"""Simple tool-using AI agent."""
from langchain_openai import ChatOpenAI
from langchain.agents import create_tool_calling_agent, AgentExecutor
from langchain_core.tools import tool
from langchain_core.prompts import ChatPromptTemplate

@tool
def calculator(expression: str) -> str:
    """Evaluate a math expression."""
    return str(eval(expression, {"__builtins__": {}}, {}))

@tool
def summarize(text: str) -> str:
    """Summarize text in one sentence."""
    return ChatOpenAI(model="gpt-4o-mini").invoke(f"Summarize in one sentence: {text}").content

llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)
prompt = ChatPromptTemplate.from_messages([("system","You are a helpful agent. Use tools when needed."),("human","{input}"),("placeholder","{agent_scratchpad}")])
agent = create_tool_calling_agent(llm, [calculator, summarize], prompt)
executor = AgentExecutor(agent=agent, tools=[calculator, summarize], verbose=True)
if __name__ == "__main__":
    print(executor.invoke({"input": input("Task: ")})["output"])
