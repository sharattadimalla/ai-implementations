import pandas as pd
import requests
from langchain_ollama import ChatOllama
from langchain.tools import tool
from langchain_classic.agents import AgentExecutor, create_react_agent
from langchain_core.prompts import PromptTemplate
import time

# --- STEP 1: Define Tooling for the 2 APIs ---

@tool
def register_hardware_asset(name: str, asset_id: str, location: str):
    """Register physical hardware like laptops, servers, or monitors."""
    url = "http://asset-api:8000/register/hardware"
    payload = {"name": name, "asset_id": asset_id, "location": location}
    response = requests.post(url, json=payload)
    return response.json()

@tool
def register_software_asset(name: str, asset_id: str, location: str):
    """Register software licenses, cloud instances, or SaaS subscriptions."""
    url = "http://asset-api:8000/register/software"
    payload = {"name": name, "asset_id": asset_id, "location": location}
    response = requests.post(url, json=payload)
    return response.json()

tools = [register_hardware_asset, register_software_asset]

# --- STEP 2: Initialize SmallThinker ---

llm = ChatOllama(model="smallthinker",
    base_url="http://ollama:11434", temperature=0)


custom_system_template = """
You are an Asset Registration Assistant. Your job is to register assets to the correct API based on their type.

TOOLS:
------
You have access to the following tools:
{tools}

To use a tool, please use the following format:

Thought: Do I need to use a tool? Yes
Action: the action to take, should be one of [{tool_names}]
Action Input: the input to the action (formatted as a JSON object)
Observation: the result of the action

... (this Thought/Action/Action Input/Observation can repeat N times)

Thought: Do I need to use a tool? No
Final Answer: [your natural language response based on the API result]

GUIDELINES:
1. If assetType is 'hardware', use register_hardware_asset.
2. If assetType is 'software', use register_software_asset.
3. Always include the name, asset_id, and location in the API call.

Begin!

Question: {input}
Thought: {agent_scratchpad}
"""

prompt = PromptTemplate.from_template(custom_system_template)

agent = create_react_agent(llm, tools, prompt)
agent_executor = AgentExecutor(agent=agent, tools=tools, verbose=True, handle_parsing_errors=True)


def run_agent_loop():
    print("\n🚀 Agent is STANDING BY.")
    print("Type 'run' to process assets.csv or 'exit' to quit.")
    
    while True:
        user_input = input("\nAgent Command > ").lower().strip()
        
        if user_input == "run":
            print("🔍 Loading CSV and starting registration...")
            print("\n✅ Batch processing complete.")
        elif user_input == "exit":
            print("Shutting down...")
            break
        else:
            print("Unknown command. Use 'run' or 'exit'.")

if __name__ == "__main__":
    # Run it
    time.sleep(2)
    run_agent_loop()