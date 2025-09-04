from transformers import pipeline

# Load sentiment analysis pipeline (free, Hugging Face)
sentiment_pipeline = pipeline("sentiment-analysis")

def analyze_sentiment(text: str):
    """Analyze sentiment of the text."""
    result = sentiment_pipeline(text)
    return result[0]['label'], result[0]['score']  # e.g., 'NEGATIVE', 0.99
