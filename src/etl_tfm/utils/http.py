import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

def session_with_retry(total: int = 5, backoff: float = 0.5) -> requests.Session:
    """
    Return a requests.Session with exponential backoff retries for 429/5xx.
    """
    s = requests.Session()
    retries = Retry(
        total=total,
        backoff_factor=backoff,
        status_forcelist=(429, 500, 502, 503, 504),
        allowed_methods=frozenset(["GET", "POST"])
    )
    s.mount("https://", HTTPAdapter(max_retries=retries))
    s.mount("http://", HTTPAdapter(max_retries=retries))
    return s

