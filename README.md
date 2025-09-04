# AI-Driven Customer Support Multi-Agent System

## Overview
This project develops a scalable, industry-level multi-agent AI system for customer support, automating key processes to enhance efficiency, reduce response times, and improve satisfaction. It leverages free resources like Ollama (LLM), LangChain (agents), Hugging Face (embeddings/sentiment), FAISS (vector search), and scikit-learn (ML). The system is designed for real-time scenarios, with novel features like sentiment analysis and proactive notifications, making it hackathon-ready.

## Key Features
- **Conversation Processing**: Summarizes customer queries and extracts actions (e.g., escalations).
- **Resolution Recommendation**: Uses Retrieval-Augmented Generation (RAG) on historical data to suggest solutions.
- **Task Routing**: Intelligently routes issues to teams (e.g., Technical Support).
- **Time Estimation**: Predicts resolution time using a trained ML model.
- **Sentiment Analysis**: Real-time detection of customer sentiment for prioritization.
- **Proactive Notifications**: Alerts for critical or negative-sentiment issues.
- **API & UI**: FastAPI backend for API access, Streamlit frontend for demos.
- **Scalability**: Asynchronous processing, vector databases for fast queries.

## Architecture
- **Agents** (in `/agents`):
  - `summary_agent.py`: Processes conversations for summaries and actions.
  - `resolution_agent.py`: Recommends resolutions via RAG.
  - `routing_agent.py`: Routes tasks to teams.
  - `estimator_agent.py`: Estimates resolution time.
- **Utils** (in `/utils`):
  - `sentiment_analysis.py`: Sentiment detection.
  - `notifications.py`: Mock proactive alerts.
- **Main App**: `main.py` (FastAPI), `app.py` (Streamlit UI).
- **Data**: Historical tickets in CSV for training/RAG.

## Installation & Setup
1. **Clone or Download** the project.
2. **Install Dependencies**:
   ```
   pip install -r requirements.txt
   ```
3. **Setup Ollama** (Free LLM):
   - Download from [ollama.ai](https://ollama.ai).
   - Run `ollama serve`.
   - Pull model: `ollama pull llama3`.
4. **Train ML Model** (for estimation):
   ```
   python agents/estimator_agent.py
   ```
5. **Run the System**:
   - API: `uvicorn main:app --reload` (runs on http://localhost:8000).
   - UI: `streamlit run app.py` (opens browser).

## Running with Docker

For huge-scale, industry-level deployment:

1. Build the Docker image: `docker build -t customer-support .`
2. Run the container: `docker run -p 8000:8000 customer-support`

Note: Ollama must be running locally for LLM. For full containerization, use Ollama's Docker image separately.

## Usage
- **API**: Send POST to `/process` with JSON: `{"conversation": "Customer conversation text"}`.
- **UI**: Paste conversation in Streamlit and click "Process" for results.
- **Example Output**: Summary, actions, sentiment, recommendation, routing, estimated time.

## Testing

- Run automated tests: `pytest tests/`
- Run manual test: `python test_system.py`
- Access API docs at http://localhost:8000/docs

## Industry Scalability

- Containerized with Docker for easy deployment.
- Comprehensive logging and error handling.
- Async processing for high throughput.
- Suitable for popular companies handling millions of queries.

## Additional Features for Scale

- Integrate with databases (e.g., PostgreSQL) for storing conversations.
- Add authentication (e.g., OAuth) for secure API access.
- Use Redis for caching RAG results.
- Deploy on Kubernetes for auto-scaling.

## Datasets
- `Historical_ticket_data.csv`: 17 sample tickets with categories, sentiments, priorities, solutions.
- `Conversation/`: 5 sample conversations for testing.

## Novel Innovations
- Real-time sentiment analysis to prioritize urgent cases.
- Proactive notifications to prevent delays.
- ML-driven time estimation for workflow optimization.
- Scalable RAG for accurate recommendations.

## Deployment
- **Cloud**: Deploy on AWS/GCP with Ollama in container.

## Contributing
Clean code with docstrings; add tests for robustness.

## License
MIT (Free and open-source).
