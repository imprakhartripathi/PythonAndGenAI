"""Solutions for the Working with APIs in Python assignment."""

from __future__ import annotations

from typing import Any, Iterable


def fetch_public_api_data(url: str) -> dict[str, Any]:
    import requests

    response = requests.get(url)
    response.raise_for_status()
    return response.json()


def create_new_resource(url: str, payload: dict[str, Any]) -> str:
    import requests

    response = requests.post(url, json=payload)
    return "Comment submitted successfully." if response.status_code in {200, 201} else "Request failed."


def handle_api_timeout(url: str, timeout: int = 3) -> str:
    import requests

    try:
        requests.get(url, timeout=timeout)
        return "Request completed successfully."
    except requests.exceptions.Timeout:
        return f"Request timed out after {timeout} seconds."


def fetch_all_posts(url: str) -> list[str]:
    import requests

    response = requests.get(url)
    response.raise_for_status()
    posts = response.json()
    return [f"Post {index}: {post.get('title', '')}" for index, post in enumerate(posts, start=1)]


def update_record(url: str, payload: dict[str, Any]) -> str:
    import requests

    response = requests.put(url, json=payload)
    response.raise_for_status()
    return "Record updated successfully."


def handle_api_errors(url: str) -> str:
    import requests

    try:
        response = requests.get(url)
        response.raise_for_status()
        return "Request completed successfully."
    except requests.exceptions.HTTPError as exc:
        status = getattr(exc.response, "status_code", None)
        if status == 404:
            return "Error: Resource not found (404)"
        if status and status >= 500:
            return f"Error: Server error ({status})"
        return f"HTTP Error: {exc}"
    except requests.exceptions.RequestException as exc:
        return f"Error: {exc}"


def api_chaining(base_url: str) -> dict[str, Any]:
    import requests

    user_response = requests.get(f"{base_url.rstrip('/')}/users/1")
    user_response.raise_for_status()
    user = user_response.json()

    posts_response = requests.get(f"{base_url.rstrip('/')}/posts", params={"userId": 1})
    posts_response.raise_for_status()
    posts = posts_response.json()

    return {
        "user": user.get("name", ""),
        "post_titles": [post.get("title", "") for post in posts],
    }


def authentication_header(url: str, token: str) -> str:
    import requests

    headers = {"Authorization": f"Bearer {token}"}
    response = requests.get(url, headers=headers)
    response.raise_for_status()
    return "Authenticated request successful."


def paginated_api_results(url: str) -> list[Any]:
    import requests

    results: list[Any] = []
    next_url = url
    while next_url:
        response = requests.get(next_url)
        response.raise_for_status()
        data = response.json()
        if isinstance(data, dict):
            results.extend(data.get("results", []))
            next_url = data.get("next")
        else:
            results.extend(data)
            next_url = None
    return results


if __name__ == "__main__":
    print(handle_api_timeout("https://example.com", timeout=3))
