"""Solutions for the Basic Regular Expressions and Exception Handling assignment."""

from __future__ import annotations

import re
from pathlib import Path
from typing import Callable, Iterable, List, Sequence


def safe_divide(numerator, denominator):
    """Divide two values while handling invalid types and divide-by-zero."""
    try:
        left = float(numerator)
        right = float(denominator)
        return left / right
    except ZeroDivisionError:
        return "Error: Cannot divide by zero."
    except (TypeError, ValueError):
        return "Error: Invalid input type."


def starts_with_capital(text: str) -> str:
    """Return whether a string starts with a capital letter."""
    if re.match(r"^[A-Z]", text or ""):
        return "Starts with a capital letter."
    return "Does not start with a capital letter."


def log_exception_to_file(func: Callable, *args, log_file: str = "error.log", **kwargs):
    """Run a callable and log any exception to a file."""
    try:
        return func(*args, **kwargs)
    except Exception as exc:  # noqa: BLE001 - assignment explicitly requires broad logging
        Path(log_file).write_text(f"{type(exc).__name__}: {exc}\n", encoding="utf-8")
        return None


def validate_emails(emails: Sequence[str]) -> List[str]:
    """Validate a collection of emails and return formatted results."""
    pattern = re.compile(r"^[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}$")
    results = []
    for email in emails:
        if pattern.match(email or ""):
            results.append(f"Valid: {email}")
        else:
            results.append(f"Invalid: {email}")
    return results


def extract_urls(text: str) -> List[str]:
    """Extract http and https URLs from text."""
    return re.findall(r"https?://\S+", text or "")


def read_or_create_file(file_path: str) -> str:
    """Read a file or create it if it does not exist."""
    path = Path(file_path)
    try:
        return path.read_text(encoding="utf-8")
    except FileNotFoundError:
        path.write_text("", encoding="utf-8")
        return "File not found. Creating a new file..."


def validate_form(name: str, email: str, phone: str) -> str:
    """Validate name, email, and phone number fields."""
    if not name or not email or not phone:
        raise ValueError("Missing form value.")

    name_pattern = re.compile(r"^[A-Za-z]+(?: [A-Za-z]+)*$")
    email_pattern = re.compile(r"^[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}$")
    phone_pattern = re.compile(r"^\d{10}$")

    if not name_pattern.match(name):
        raise ValueError("Invalid name.")
    if not email_pattern.match(email):
        raise ValueError("Invalid email.")
    if not phone_pattern.match(phone):
        raise ValueError("Invalid phone number.")
    return "Valid inputs."


def analyze_log_lines(lines: Iterable[str]) -> List[str]:
    """Extract timestamps and IP addresses from valid log lines."""
    pattern = re.compile(r"^(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}) - (\d{1,3}(?:\.\d{1,3}){3})$")
    results = []
    for line in lines:
        try:
            match = pattern.match(line.strip())
            if not match:
                raise ValueError("Invalid log line")
            timestamp, ip = match.groups()
            results.append(f"Timestamp: {timestamp} | IP: {ip}")
        except Exception:
            continue
    return results


def clean_data(text: str) -> str:
    """Remove unwanted characters from text."""
    try:
        return re.sub(r"[^a-zA-Z0-9: ]", "", text)
    except Exception as exc:  # noqa: BLE001 - assignment explicitly requires exception handling
        return f"Unreadable data: {exc}"


def clean_file(input_path: str, output_path: str | None = None) -> str:
    """Read, clean, and optionally write data from a file."""
    try:
        raw_text = Path(input_path).read_text(encoding="utf-8")
        cleaned = clean_data(raw_text)
        if output_path:
            Path(output_path).write_text(cleaned, encoding="utf-8")
        return f"Cleaned Data: {cleaned}"
    except Exception:
        return "Unreadable file skipped."


if __name__ == "__main__":
    print(safe_divide(10, "a"))
    print(starts_with_capital("Python"))
    print(extract_urls("Visit https://google.com and http://github.com"))
