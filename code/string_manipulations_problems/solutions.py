"""Solutions for the String Manipulations problems sheet."""

from __future__ import annotations

import re
import unicodedata
from collections import Counter


def anonymize_logs(text: str) -> str:
    text = re.sub(r"[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}", "[EMAIL_MASKED]", text)
    text = re.sub(r"\b\d{1,3}(?:\.\d{1,3}){3}\b", "[IP_MASKED]", text)
    return text


def format_template(template: str, data: dict[str, str]) -> str:
    return template.format(**data)


def extract_context(paragraph: str, keyword: str, window: int = 5) -> str:
    words = paragraph.split()
    for index, word in enumerate(words):
        if word.rstrip(".,!?").lower() == keyword.lower():
            start = max(0, index - window)
            end = min(len(words), index + window + 1)
            return " ".join(words[start:end])
    return ""


def sanitize_html(text: str) -> str:
    text = re.sub(r"<(?!/?(?:b|i|u)\b)[^>]+>", "", text)
    return text


def palindrome_ids(values):
    return [value for value in values if value == value[::-1]]


def normalize_email_domains(emails):
    return [email.strip().lower() for email in emails]


def parse_financial_report(text: str):
    return [(symbol, int(amount)) for symbol, amount in re.findall(r"([₹$€])\s*(\d+)", text)]


def remove_accents(text: str) -> str:
    normalized = unicodedata.normalize("NFKD", text)
    return "".join(char for char in normalized if not unicodedata.combining(char))


def count_unsigned_entries(entries):
    return sum(1 for entry in entries if not entry.endswith("--signed"))


def flatten_json_string(data: str) -> str:
    import ast

    def flatten(mapping, prefix=""):
        items = []
        for key, value in mapping.items():
            new_key = f"{prefix}.{key}" if prefix else key
            if isinstance(value, dict):
                items.extend(flatten(value, new_key))
            else:
                items.append(f"{new_key}={value}")
        return items

    parsed = ast.literal_eval(data)
    return ", ".join(flatten(parsed))


def extract_comments(code: str):
    return [line for line in code.splitlines() if line.strip().startswith("#")]


def reduce_duplicate_words(text: str) -> str:
    words = text.split()
    result = []
    previous = None
    for word in words:
        if previous is None or word.lower() != previous.lower():
            result.append(word)
            previous = word
    return " ".join(result)

