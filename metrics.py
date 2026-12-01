"""NLP text analysis metrics.

The first four functions come from your existing code in information.txt.
The remaining functions are intentionally left as stubs (`pass`) for you to
implement; each docstring describes the expected return type so the Streamlit
dashboard lights up automatically as you complete them.
"""

from __future__ import annotations
import string
import nltk
from nltk.tokenize import sent_tokenize, word_tokenize
from collections import Counter

def ensure_nltk_resources() -> None:
    """Download required NLTK tokenizers/corpora if they are not already present."""
    resources = (
        ("tokenizers/punkt_tab", "punkt_tab"),
        ("tokenizers/punkt", "punkt"),
        ("corpora/stopwords", "stopwords"),
    )
    for resource_path, download_name in resources:
        try:
            nltk.data.find(resource_path)
        except LookupError:
            try:
                nltk.download(download_name, quiet=True)
            except Exception:
                # Ignore download errors here; the UI will surface a helpful message
                # if tokenization is invoked offline without local NLTK data.
                pass


# ---------------------------------------------------------------------------
# Implemented functions (from information.txt)
# ---------------------------------------------------------------------------


def count_characters(text: str) -> int:
    """Return total character count in the text."""
    return len(text)


def count_words(text: str) -> int:
    """Return count of alphabetic word tokens using NLTK word_tokenize."""
    tokens = word_tokenize(text)
    words = [word for word in tokens if word.isalpha()]
    return len(words)


def count_sentences(text: str) -> int:
    """Return count of sentences using NLTK sent_tokenize."""
    if not text.strip():
        return 0
    return len(sent_tokenize(text))


def count_unique_words(text: str) -> int:
    """Return count of unique case-insensitive alphabetic words."""
    tokens = word_tokenize(text)
    words = [word.lower() for word in tokens if word.isalpha()]
    return len(set(words))

def content_vs_function_words(text: str) -> tuple[float, float] | None:
    """Return (content_percentage, function_percentage) adding up to 100.0."""
    function_words = {
    "the", "is", "a", "an", "in", "on",
    "and", "of", "to", "for", "with",
    "at", "by", "from", "are", "was",
    "were", "be", "am", "it", "that"}
    tokens = word_tokenize(text.lower())

    words = [word for word in tokens if word.isalpha()]
    if not words:
        return (0.0, 0.0)

    content_count = sum(1 for word in words if word not in function_words)
    function_count = len(words) - content_count

    total = len(words)
    content_pct = (content_count / total) * 100
    function_pct = (function_count / total) * 100

    return (round(content_pct, 1), round(function_pct, 1))


def count_paragraphs(text: str) -> int | None:
    """Return the number of non-empty paragraphs in the text."""
    lines=text.split("\n")
    paragraphs = [l.strip() for l in lines if l.strip()]
    return len(paragraphs)


def average_sentence_length(text: str) -> float | None:
    """Return the average number of words per sentence."""
    sentences=sent_tokenize(text)
    if not sentences:
        return 0.0

    total_words = 0
    for s in sentences:
        total_words += count_words(s)
    return round(total_words / len(sentences), 1)


def count_questions(text: str) -> int | None:
    """Return the number of sentences ending with '?'."""
    sentences=sent_tokenize(text)
    questions=[
        s.strip() for s in sentences 
        if s.strip().endswith("?")
    ]
    return len(questions)


def count_exclamations(text: str) -> int | None:
    """Return the number of sentences ending with '!'."""
    sentences = sent_tokenize(text)
    exclamations=[s.strip() for s in sentences if s.strip().endswith("!")]
    return len(exclamations)

def count_numbers(text: str) -> int | None:
    """Return how many numbers appear in the text."""
    tokens=word_tokenize(text)
    numbers = [ num for num in tokens if num.isdigit() ]
    return len(numbers)


def sum_numbers(text: str) -> float | None:
    """Return the sum of all numbers found in the text."""
    tokens=word_tokenize(text)
    numbers = [ int(num) for num in tokens if num.isdigit() ]
    return sum(numbers)


def top_words(text: str, n: int = 12) -> list[tuple[str, int]] | dict[str, int] | None:
    """Return top `n` most frequent non-stop words as [(word, count), ...] or {word: count}."""
    tokens=word_tokenize(text)
    norm_tokens=[t.lower() for t in tokens if t.isalpha()]
    freq=Counter(norm_tokens)
    return freq.most_common(n)


def word_length_distribution(text: str) -> dict[int, int] | None:
    """Return {word_length: frequency} mapping for words in the text."""
    tokens=word_tokenize(text)
    words=[w.lower() for w in tokens if w.isalpha()]
    distribution = {}
    if not words:
        return {}
    else:
        for word in words:
            length=len(word)
            if length in distribution:
                distribution[length] += 1
            else:
                distribution[length] = 1
        return distribution


def text_composition(text: str) -> dict[str, int] | None:
    """Return character counts with keys: 'Letters', 'Spaces', 'Punctuation', 'Numbers'."""
    letters=0
    spaces=0
    punc=0
    numbers=0
    for char in text:
        if char.isalpha():
            letters +=1
        elif char.isspace():
            spaces +=1
        elif char.isdigit():
            numbers+=1
        else:
            punc+=1
    return {
        'Letters':letters,
        'Spaces':spaces,
        'Punctuation':punc,
        'Numbers':numbers
    }


def lexical_diversity(text: str) -> float | None:
    """Return vocabulary richness percentage (0.0 to 100.0) for the Gauge."""
    text=text.lower()
    table=str.maketrans("","",string.punctuation)
    text=text.translate(table)
    tokens=word_tokenize(text)
    words=[t for t in tokens if t.isalpha()]
    if not words:
        return 0.0
    unique_words=len(set(words))
    total_words=len(words)
    return (unique_words/total_words)*100


def estimated_reading_time(text: str) -> float | None:
    """Return estimated reading time in minutes (e.g. words / 200.0) for the Gauge."""
    text=text.lower()
    table=str.maketrans("","",string.punctuation)
    text=text.translate(table)
    tokens=word_tokenize(text)
    words=[t for t in tokens if t.isalpha()]
    return (len(words)/200)