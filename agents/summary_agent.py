from langchain.agents import AgentExecutor, create_openai_tools_agent
from langchain.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain.tools import tool
from langchain_community.llms import Ollama
import json

# Initialize LLM with Ollama (free, local)
llm = Ollama(model="llama3")

# Custom tool for extracting actions
@tool
def extract_actions(conversation: str) -> str:
    """Extract actionable items from the conversation."""
    # Simple extraction logic; in production, use more advanced NLP
    actions = []
    if "escalate" in conversation.lower():
        actions.append("Escalate to technical team")
    if "follow-up" in conversation.lower():
        actions.append("Schedule follow-up")
    if "refund" in conversation.lower():
        actions.append("Process refund")
    return json.dumps(actions)

# Prompt for summary and action extraction
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a customer support agent. Summarize the conversation and extract key actions."),
    ("human", "{conversation}"),
    MessagesPlaceholder(variable_name="agent_scratchpad"),
])

# Create agent
agent = create_openai_tools_agent(llm, [extract_actions], prompt)
agent_executor = AgentExecutor(agent=agent, tools=[extract_actions], verbose=True)

def process_conversation(conversation: str):
    """Process a new conversation for summary and actions."""
    result = agent_executor.invoke({"conversation": conversation})
    summary = result["output"]
    actions = extract_actions(conversation)
    return {"summary": summary, "actions": json.loads(actions)}
