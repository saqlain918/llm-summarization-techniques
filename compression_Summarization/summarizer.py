# summarizer.py
from config import model

def abstractive_summary(document: str, length: int = 150) -> str:
    """Generate an abstractive summary."""
    prompt = f"Summarize the following document in under {length} words:\n\n{document}"
    response = model.generate_content(prompt)
    return response.text


def extractive_summary(document: str, sentences: int = 5) -> str:
    """Extract key sentences from the document."""
    prompt = f"Extract the {sentences} most important sentences from this document:\n\n{document}"
    response = model.generate_content(prompt)
    return response.text


def map_reduce_summary(document: str) -> str:
    """Summarize document in a map-reduce style with a single Gemini request."""
    prompt = f"""
    Perform a map-reduce summarization on the following document.

    Steps:
    1. Split the text into logical sections internally.
    2. Create partial summaries for each section.
    3. Combine them into one coherent, concise summary.

    Document:
    {document}
    """

    response = model.generate_content(prompt)
    return response.text



def chain_of_density_summary(document: str) -> str:
    """Chain-of-Density summarization in a single Gemini request (free-tier safe)."""
    prompt = f"""
    Apply the chain-of-density summarization method on the following document.

    Instructions:
    1. First, imagine a 1-sentence ultra-short summary.
    2. Then, expand it by adding only the most critical missing facts.
    3. Finally, refine it into a dense but concise final summary.

    Document:
    {document}
    """

    response = model.generate_content(prompt)
    return response.text

