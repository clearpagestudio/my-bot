"""Decides which helper answers a message."""

HELPERS = {
    "coder":     ["error", "bug", "code", "fix", "pytest"],
    "summarizer": ["summary", "summarize", "tldr", "recap"],
    "research":  ["search", "find", "source", "news"],
}

DEFAULT_HELPER = "general"


def pick_helper(text):
    lowered = text.lower()
    for name, words in HELPERS.items():
        for word in words:
            if word in lowered:
                return name
    return DEFAULT_HELPER


def pick_model(text, default_model="gpt-5.1"):
    first_word = text.strip().split(" ")[0].lower()
    known = ("gpt", "claude", "gemini", "premium", "fast")
    if first_word.startswith(known):
        return first_word, text.strip().split(" ", 1)[-1]
    return default_model, text


def route(text):
    model, clean_text = pick_model(text)
    helper = pick_helper(clean_text)
    return {"helper": helper, "model": model, "text": clean_text}
