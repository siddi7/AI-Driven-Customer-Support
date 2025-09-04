import requests

# Sample conversation from dataset
sample_conversation = """
Customer: "Hi there! I’ve been trying to install the latest update for your design software for hours. It keeps failing at 75% with an ‘unknown error.’ What’s wrong?"
Agent: "Hello! Thank you for reaching out. Let me help troubleshoot. Could you share a screenshot of the error message and confirm your operating system version?"
Customer: "Sure, it’s Windows 11. Here’s the screenshot: [image link]. I’ve restarted twice, same issue."
Agent: "Thank you for the details. This is a known conflict with third-party antivirus tools. Could you temporarily disable your antivirus and retry? I’ll also send a direct download link as a workaround."
Customer: "Oh, disabling the antivirus worked! Installation completed. Thanks for your help!"
Agent: "You’re welcome! Let us know if you need further assistance. Have a great day!"
"""

# Test the API (ensure uvicorn is running)
try:
    response = requests.post("http://localhost:8000/process", json={"conversation": sample_conversation})
    if response.status_code == 200:
        result = response.json()
        print("Test Passed! Results:")
        for key, value in result.items():
            print(f"{key}: {value}")
    else:
        print(f"Test Failed: {response.status_code}")
except Exception as e:
    print(f"Error: {e}. Ensure the API is running.")

# Additional tests: Test sentiment, etc.
from utils.sentiment_analysis import analyze_sentiment
sentiment = analyze_sentiment(sample_conversation)
print(f"Sentiment Test: {sentiment}")
