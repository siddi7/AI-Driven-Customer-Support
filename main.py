from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from agents.summary_agent import process_conversation
from agents.resolution_agent import recommend_resolution
from agents.routing_agent import route_task
from agents.estimator_agent import estimate_time
from utils.sentiment_analysis import analyze_sentiment
from utils.notifications import send_notification
from langchain.prompts import PromptTemplate
from langchain_community.llms import Ollama
import logging

# Setup logging for industry scalability
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(title="AI-Driven Customer Support Multi-Agent System", version="1.0.0")

class ConversationRequest(BaseModel):
    conversation: str

# Initialize LLM for dynamic category extraction
llm = Ollama(model="llama3")
category_prompt = PromptTemplate.from_template("""
Classify the issue category from this conversation: {conversation}.
Categories: Software Installation Failure, Network Connectivity Issue, Device Compatibility Error, Account Synchronization Bug, Payment Gateway Integration Failure.
Return only the category name.
""")

def extract_category(conversation: str) -> str:
    """Dynamically extract category using LLM."""
    try:
        result = llm.invoke(category_prompt.format(conversation=conversation))
        category = result.content.strip()
        logger.info(f"Extracted category: {category}")
        return category
    except Exception as e:
        logger.error(f"Error extracting category: {e}")
        return "General Inquiry"  # Fallback

@app.post("/process")
async def process_conversation_endpoint(request: ConversationRequest):
    try:
        conversation = request.conversation
        logger.info("Processing new conversation")
        
        # Summary and actions
        summary_result = process_conversation(conversation)
        summary = summary_result["summary"]
        actions = summary_result["actions"]
        logger.info("Summary and actions extracted")
        
        # Sentiment
        sentiment, score = analyze_sentiment(conversation)
        logger.info(f"Sentiment analyzed: {sentiment}")
        
        # Dynamic category extraction
        category = extract_category(conversation)
        
        # Resolution recommendation
        resolution = recommend_resolution(conversation)
        logger.info("Resolution recommended")
        
        # Routing
        team = route_task(conversation)
        logger.info(f"Routed to: {team}")
        
        # Estimation
        estimated_time = estimate_time(category, sentiment)
        logger.info(f"Estimated time: {estimated_time} days")
        
        # Proactive notification
        if sentiment == "NEGATIVE" or "escalate" in conversation.lower():
            send_notification(f"Critical issue detected: {summary}")
            logger.info("Notification sent")
        
        return {
            "summary": summary,
            "actions": actions,
            "sentiment": sentiment,
            "resolution_recommendation": resolution,
            "routed_to": team,
            "estimated_resolution_time_days": estimated_time
        }
    except Exception as e:
        logger.error(f"Error processing conversation: {e}")
        raise HTTPException(status_code=500, detail="Internal server error")
