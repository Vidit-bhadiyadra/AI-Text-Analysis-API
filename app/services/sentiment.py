from transformers import pipeline

# import sentiment analysis model once
sentiment_pipeline = pipeline("sentiment-analysis")

def analyze_sentiment(text: str):
    result = sentiment_pipeline(text)

    return result[0]