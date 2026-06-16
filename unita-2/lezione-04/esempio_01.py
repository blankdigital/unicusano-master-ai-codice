import time
import requests

def call_api(url: str, token: str, payload: dict, retries: int = 3) -> dict:
    """POST autenticata con retry esponenziale sui 5xx e timeout."""
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json",
    }
    backoff = 1
    for attempt in range(retries):
        try:
            r = requests.post(url, json=payload, headers=headers, timeout=10)
            # 4xx sono errori applicativi (auth, validazione): inutile ritentare
            if 400 <= r.status_code < 500:
                r.raise_for_status()
            # 5xx sono errori transitori del server: ritenta
            if 500 <= r.status_code < 600:
                raise requests.HTTPError(f"Server error: {r.status_code}")
            return r.json()
        except (requests.HTTPError, requests.ConnectionError, requests.Timeout) as e:
            # I 4xx sono già stati propagati sopra senza retry
            if 400 <= getattr(getattr(e, 'response', None), 'status_code', 0) < 500:
                raise
            if attempt == retries - 1:
                raise
            time.sleep(backoff)
            backoff *= 2
