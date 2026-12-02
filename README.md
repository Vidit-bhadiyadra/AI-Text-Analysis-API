# AI Text Analysis API

A FastAPI-based REST API that uses pretrained Hugging Face Transformer models to perform different natural language processing tasks.

## Features

- Sentiment Analysis
- Text Summarization
- Text Classification
- Question Answering

## Technologies Used

- Python 3.12
- FastAPI
- Uvicorn
- Pydantic
- Hugging Face Transformers
- PyTorch

## Project Structure

```text
6 - AI_Text_Analysis_API/
│
├── app/
│   ├── main.py
│   │
│   ├── models/
│   │   ├── __init__.py
│   │   └── schemas.py
│   │
│   ├── services/
│   │   ├── __init__.py
│   │   ├── sentiment.py
│   │   ├── summarizer.py
│   │   ├── classifier.py
│   │   └── question_answering.py
│   │
│   └── routes/
│       ├── __init__.py
│       ├── sentiment.py
│       ├── summarize.py
│       ├── classify.py
│       └── qa.py
│
├── requirements.txt
├── .gitignore
└── README.md