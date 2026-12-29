"""Talk to Buddy from the terminal. The server must be running."""
import uuid

import httpx

from app.core.config import get_settings

URL = "http://127.0.0.1:8000/api/v1/chat"


def main() -> None:
    headers = {"X-Buddy-Token": get_settings().buddy_api_token.get_secret_value()}
    session_id = uuid.uuid4().hex
    print("Type 'exit' to quit.")
    while (message := input("You: ").strip()) != "exit":
        if not message:
            continue
        try:
            response = httpx.post(
                URL,
                headers=headers,
                json={"session_id": session_id, "message": message},
                timeout=90,
            )
            response.raise_for_status()
            print("Buddy:", response.json()["reply"])
        except httpx.HTTPError as error:
            print("Error:", error)


if __name__ == "__main__":
    main()
