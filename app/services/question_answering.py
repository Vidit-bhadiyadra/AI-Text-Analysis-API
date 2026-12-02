import torch
from transformers import AutoTokenizer, AutoModelForQuestionAnswering


MODEL_NAME = "distilbert-base-cased-distilled-squad"


tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)

model = AutoModelForQuestionAnswering.from_pretrained(
    MODEL_NAME
)

model.eval()


def answer_question(context: str, question: str):

    inputs = tokenizer(
        question,
        context,
        return_tensors="pt",
        truncation=True,
        max_length=512
    )

    with torch.no_grad():
        outputs = model(**inputs)

    start_logits = outputs.start_logits[0]
    end_logits = outputs.end_logits[0]

    start_probs = torch.softmax(
        start_logits,
        dim=0
    )

    end_probs = torch.softmax(
        end_logits,
        dim=0
    )

    best_score = 0.0
    best_start = 0
    best_end = 0

    max_answer_words = 8

    for start in range(len(start_logits)):

        if inputs["input_ids"][0][start].item() in {
            tokenizer.cls_token_id,
            tokenizer.sep_token_id
        }:
            continue

        max_end = min(
            start + 15,
            len(end_logits)
        )

        for end in range(start, max_end):

            if inputs["input_ids"][0][end].item() in {
                tokenizer.cls_token_id,
                tokenizer.sep_token_id
            }:
                continue

            answer_tokens = inputs["input_ids"][0][
                start:end + 1
            ]

            answer = tokenizer.decode(
                answer_tokens,
                skip_special_tokens=True
            ).strip()

            word_count = len(answer.split())

            if word_count == 0:
                continue

            if word_count > max_answer_words:
                continue

            score = (
                start_probs[start].item()
                * end_probs[end].item()
            )

            if score > best_score:
                best_score = score
                best_start = start
                best_end = end

    answer_tokens = inputs["input_ids"][0][
        best_start:best_end + 1
    ]

    answer = tokenizer.decode(
        answer_tokens,
        skip_special_tokens=True
    ).strip()

    return {
        "answer": answer,
        "score": round(best_score, 4)
    }