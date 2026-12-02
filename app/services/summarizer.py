import torch

from transformers import AutoTokenizer, AutoModelForSeq2SeqLM


MODEL_NAME = "facebook/bart-large-cnn"


# Load tokenizer
tokenizer = AutoTokenizer.from_pretrained(
    MODEL_NAME
)


# Load model
model = AutoModelForSeq2SeqLM.from_pretrained(
    MODEL_NAME
)


# Set model to evaluation mode
model.eval()

def summarize_text(text: str):

    # Tokenize the text
    encoded = tokenizer(
        text,
        return_tensors="pt",
        max_length=1024,
        truncation=True
    )

    # Extract tensors
    input_ids = encoded["input_ids"]
    attention_mask = encoded["attention_mask"]

    # Generate summary
    with torch.no_grad():

        summary_ids = model.generate(
            input_ids=input_ids,
            attention_mask=attention_mask,
            max_length=200,
            min_length=30,
            num_beams=4,
            early_stopping=True
        )

    # Convert generated tokens into text
    summary = tokenizer.decode(
        summary_ids[0],
        skip_special_tokens=True
    )

    return summary