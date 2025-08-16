from langchain_mcp_adapters.client import MultiServerMCPClient
from langgraph.prebuilt import create_react_agent
from langchain_groq import ChatGroq

from dotenv import load_dotenv
load_dotenv()
import os

import asyncio

async def main():
    client=MultiServerMCPClient(
        {
            "match":{
                "command": "python",
                "args":["mathserver.py"],
                "transport": "stdio"
            },
            "weather":{
                "url":"http://localhost:8000/mcp",
                "transport": "streamable_http"
            }
        }
    )
    
    os.environ["GROQ_API_KEY"] = os.getenv("GROQ_API_KEY")

    tools = await client.get_tools()
    model = ChatGroq()
    agent = create_react_agent(model=model, tools=tools)
    
    math_response = await agent.ainvoke(
        {"message":[{"role":"user", "content":"What is 2+2 and 3*4?"}]},
    )
    
    print("Math response:", math_response['messages'][-1].content)
    
    
    weather_response = await agent.ainvoke(
        {"messages": [{"role": "user", "content": "what is the weather in California?"}]}
    )
    print("Weather response:", weather_response['messages'][-1].content)
    
    

asyncio.run(main())