from transformers import pipeline

# Load the classifier model once
classifier_pipeline = pipeline(
   "zero-shot-classification",
    model="facebook/bart-large-mnli"
    )

def classify_text(text: str):

    labels = [
        "technology",
        "sports",
        "politics",
        "business",
        "entertainmnet",
        "health",
        "education"
    ]
    result = classifier_pipeline(text, candidate_labels=labels)

    return result