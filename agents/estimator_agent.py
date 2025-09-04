import pandas as pd
from sklearn.preprocessing import LabelEncoder
from sklearn.linear_model import LinearRegression
import joblib

# Load data
df = pd.read_csv('Historical_ticket_data.csv')

# Map priority to days (dummy resolution time)
priority_map = {'High': 2, 'Medium': 3, 'Critical': 1, 'Low': 4}
df['resolution_days'] = df['Priority'].map(priority_map)

# Encode features
le_category = LabelEncoder()
le_sentiment = LabelEncoder()
df['category_encoded'] = le_category.fit_transform(df['Issue Category'])
df['sentiment_encoded'] = le_sentiment.fit_transform(df['Sentiment'])

X = df[['category_encoded', 'sentiment_encoded']]
y = df['resolution_days']

# Train model
model = LinearRegression()
model.fit(X, y)

# Save model
joblib.dump(model, 'resolution_time_model.pkl')
joblib.dump(le_category, 'le_category.pkl')
joblib.dump(le_sentiment, 'le_sentiment.pkl')

def estimate_time(category: str, sentiment: str):
    """Estimate resolution time in days."""
    category_encoded = le_category.transform([category])[0]
    sentiment_encoded = le_sentiment.transform([sentiment])[0]
    prediction = model.predict([[category_encoded, sentiment_encoded]])
    return round(prediction[0])
