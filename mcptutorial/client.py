from langchain_mcp_adapters.client import MultiServerMCPClient
#from langgraph.prebuilt import create_agent
from langchain.agents import create_agent
from langchain_groq import ChatGroq

from dotenv import load_dotenv
load_dotenv()

import asyncio

async def main():
    client=MultiServerMCPClient(
        {
            "math":{
                "command":"c:/Users/ajayd/venvs/LangChainProject/Scripts/python.exe",
                "args":["mathserver.py"],
                "transport":"stdio",
            },
            "weather":{
                "url": "http://localhost:8000/mcp",
                "transport": "streamable_http",
            }
        }
    )


    tools = await client.get_tools()
    model = ChatGroq(model="qwen/qwen3.8-27b", max_tokens=300)
    agent = create_agent(
        model,tools
    )

    math_response = await agent.ainvoke(
        {"messages":[{"role":"user", "content":"what's weather in Cali today?"}]}
    )

    print("Math response:",math_response["messages"][-1].content)

asyncio.run(main())
