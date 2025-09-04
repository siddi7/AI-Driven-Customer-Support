from langchain.prompts import ChatPromptTemplate
from langchain_community.llms import Ollama

llm = Ollama(model="llama3")

prompt = ChatPromptTemplate.from_template("""
You are a routing agent. Classify the issue from the conversation and route to the appropriate team.

Conversation: {conversation}

Categories: Technical Support, Billing, General Inquiry

Route to: [Team Name]
""")

def route_task(conversation: str):
    """Route the task to the appropriate team."""
    result = llm.invoke(prompt.format(conversation=conversation))
    # Extract team from result
    if "Technical Support" in result.content:
        return "Technical Support Team"
    elif "Billing" in result.content:
        return "Billing Team"
    else:
        return "General Support Team"
