import requests

def safe_get_json(url: str, timeout: int = 5):
    try:
        r = requests.get(url, timeout=timeout)
        r.raise_for_status()
        return {"ok": True, "data": r.json(), "source": url}
    except requests.exceptions.Timeout:
        return {"ok": False, "error": "API timeout", "data": None, "source": url}
    except requests.exceptions.ConnectionError:
        return {"ok": False, "error": "Connection failed", "data": None, "source": url}
    except Exception as e:
        return {"ok": False, "error": str(e), "data": None, "source": url}
