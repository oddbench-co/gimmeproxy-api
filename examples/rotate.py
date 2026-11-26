"""Rotation on failure: keep a proxy while it works, ask for another when it fails.

pip install requests
"""
import requests

API = "https://gimmeproxy.com/api/getProxy"


def new_proxy(**filters):
    """One random verified proxy as 'protocol://ip:port', or None when nothing matches."""
    r = requests.get(API, params={"curl": "true", "protocol": "http", **filters}, timeout=10)
    return None if r.text.startswith("{") else r.text  # {"error": ...}


def fetch(url, attempts=8):
    for _ in range(attempts):
        proxy = new_proxy(maxCheckPeriod=600)
        if not proxy:
            continue
        try:
            return requests.get(url, proxies={"http": proxy, "https": proxy}, timeout=(5, 30))
        except requests.RequestException:
            pass  # dead proxy: rotate
    raise RuntimeError("no working proxy")


if __name__ == "__main__":
    print(fetch("https://example.com/").status_code)
