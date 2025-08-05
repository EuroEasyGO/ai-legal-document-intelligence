from transformers import pipeline

summarizer = pipeline("summarization", model="facebook/bart-large-cnn")

def process_document(content: bytes):
    text = content.decode("utf-8")
    summary = summarizer(text, max_length=200, min_length=50, do_sample=False)
    return {"summary": summary}
