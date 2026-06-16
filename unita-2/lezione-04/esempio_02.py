import requests

def fetch_safe(url: str) -> dict | None:
    """Esempio canonico di gestione eccezioni multi-livello per una chiamata API."""
    try:
        r = requests.get(url, timeout=10)
        r.raise_for_status()
        return r.json()
    except requests.Timeout:
        # Errore prevedibile: il server non risponde in tempo
        print(f"Timeout su {url}")
        return None
    except requests.HTTPError as e:
        # Errore HTTP (4xx/5xx): logica specifica
        print(f"Errore HTTP {e.response.status_code} su {url}")
        return None
    except Exception as e:
        # Catchall: tutto il resto, da loggare e indagare
        print(f"Errore inatteso: {type(e).__name__}: {e}")
        return None
    finally:
        # Eseguito sempre, successo o errore: utile per logging, cleanup
        print(f"Tentativo su {url} completato")
