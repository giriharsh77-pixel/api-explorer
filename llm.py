import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.environ.get("NVIDIA_API_KEY")
URL = "https://integrate.api.nvidia.com/v1/chat/completions"
MODEL = "meta/llama-3.1-8b-instruct"
TIMEOUT_SECONDS = 30


class APIKeyMissingError(Exception):
    """Raised when NVIDIA_API_KEY isn't set anywhere."""
    pass


def check_api_key():

    if not API_KEY or not API_KEY.strip():
        raise APIKeyMissingError(
            "NVIDIA_API_KEY is missing. Set it in your .env file "
            "(NVIDIA_API_KEY=\"nvapi-...\") or as an environment variable."
        )


def call_model(messages):

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json",
    }
    payload = {"model": MODEL, "messages": messages}

    try:
        response = requests.post(
            URL, headers=headers, json=payload, timeout=TIMEOUT_SECONDS
        )
        response.raise_for_status()
        data = response.json()
        return data["choices"][0]["message"]["content"]

    except requests.exceptions.Timeout:
        print("Error: the request timed out. The server may be busy — try again.")
        return None

    except requests.exceptions.ConnectionError:
        print("Error: couldn't reach the API. Check your internet connection.")
        return None

    except requests.exceptions.HTTPError:
        status = response.status_code
        if status == 429:
            print("Error: rate limit hit (429 Too Many Requests). Wait a moment and try again.")
        elif status in (401, 403):
            print(f"Error: authentication failed ({status}). Check that your API key is valid.")
        else:
            print(f"Error: API returned status {status}.")
        return None

    except requests.exceptions.RequestException as e:
        print(f"Error: request failed ({e}).")
        return None

    except (KeyError, IndexError):
        print("Error: got an unexpected response shape from the API.")
        return None
