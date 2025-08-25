from transformers import pipeline

# Initialize zero-shot classification model only once
_zs_classifier = pipeline("zero-shot-classification", model="facebook/bart-large-mnli")

# Define the labels (complaint categories)
LABELS = ["electrical", "garbage", "cleaning", "damage"]

def classify_text(text: str) -> str:
    """
    Classify a complaint text into one of the predefined categories.

    Args:
        text (str): Complaint text or transcribed audio.

    Returns:
        str: Predicted label among the predefined categories.
    """
    if not text.strip():
        return "general"

    result = _zs_classifier(text, LABELS)
    return result["labels"][0]
