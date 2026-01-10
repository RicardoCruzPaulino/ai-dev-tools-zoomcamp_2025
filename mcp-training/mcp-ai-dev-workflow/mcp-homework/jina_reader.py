"""
Jina Reader-based web page content downloader with GitHub fallback.

Primary path: Use Jina Reader (https://r.jina.ai/<url>) to get Markdown for any page.
Fallback path for GitHub repos: If the target URL points to a GitHub repository
(e.g., https://github.com/<owner>/<repo>[/...]), attempt to fetch the repo's
README.md directly from raw.githubusercontent.com.

Functions:
- fetch_markdown(url: str) -> str
- build_jina_reader_url(url: str) -> str

Exceptions:
- JinaReaderError
"""
import re
import requests
from typing import Optional, Tuple

JINA_READER_PREFIX = "https://r.jina.ai/"
DEFAULT_TIMEOUT = 20  # seconds
DEFAULT_HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
        "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    ),
    "Accept": "text/markdown, text/plain, */*",
}

class JinaReaderError(Exception):
    pass


def _normalize_url(url: str) -> str:
    url = url.strip()
    if not re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*://", url):
        url = "https://" + url
    return url.replace(" ", "%20")


def build_jina_reader_url(target_url: str) -> str:
    normalized = _normalize_url(target_url)
    if normalized.startswith(JINA_READER_PREFIX):
        return normalized
    return JINA_READER_PREFIX + normalized

# -----------------------
# GitHub-specific helpers
# -----------------------

def _parse_github_repo(url: str) -> Optional[Tuple[str, str]]:
    """Parse owner/repo from a GitHub repository URL.

    Returns (owner, repo) if detected; otherwise None.
    Accepts URLs like:
      - https://github.com/<owner>/<repo>
      - https://github.com/<owner>/<repo>/tree/<branch>
      - https://github.com/<owner>/<repo>/blob/<branch>/...
    """
    m = re.match(r"https?://github\.com/([^/]+)/([^/#?]+)", url)
    if m:
        owner, repo = m.group(1), m.group(2)
        # Strip ".git" suffix if present
        repo = repo[:-4] if repo.endswith('.git') else repo
        return owner, repo
    return None


def _github_readme_candidates(owner: str, repo: str) -> list:
    """Potential raw README locations for common branches/file names."""
    branches = ["main", "master"]
    filenames = [
        "README.md", "readme.md", "Readme.md", "README.MD",
        "README", "README.rst"
    ]
    urls = []
    for b in branches:
        for fn in filenames:
            urls.append(f"https://raw.githubusercontent.com/{owner}/{repo}/{b}/{fn}")
    return urls


def _try_fetch(url: str, *, timeout: int, headers: dict) -> Optional[str]:
    try:
        resp = requests.get(url, headers=headers, timeout=timeout)
        if resp.status_code == 200 and (resp.text or "").strip():
            return resp.text
    except requests.RequestException:
        return None
    return None


def _github_readme_fallback(url: str, *, timeout: int, headers: dict) -> Optional[str]:
    parsed = _parse_github_repo(url)
    if not parsed:
        return None
    owner, repo = parsed
    for raw_url in _github_readme_candidates(owner, repo):
        content = _try_fetch(raw_url, timeout=timeout, headers=headers)
        if content:
            return content
    return None

# -----------------------
# Public API
# -----------------------

def fetch_markdown(url: str, *, timeout: int = DEFAULT_TIMEOUT, headers: Optional[dict] = None) -> str:
    req_headers = dict(DEFAULT_HEADERS)
    if headers:
        req_headers.update(headers)

    # 1) Try Jina Reader
    jina_url = build_jina_reader_url(url)
    try:
        resp = requests.get(jina_url, headers=req_headers, timeout=timeout)
        if resp.status_code == 200 and (resp.text or "").strip():
            return resp.text
        # If status indicates potential block (403/404/429), try GitHub fallback
        if resp.status_code in (403, 404, 429):
            gh_md = _github_readme_fallback(_normalize_url(url), timeout=timeout, headers=req_headers)
            if gh_md:
                return gh_md
    except requests.RequestException:
        # In case of network error with Jina, still try GitHub fallback
        gh_md = _github_readme_fallback(_normalize_url(url), timeout=timeout, headers=req_headers)
        if gh_md:
            return gh_md
        raise

    # 2) If Jina didn't work and GitHub fallback failed, raise informative error
    snippet = resp.text[:200].replace("\n", " ") if resp is not None and resp.text else ""
    raise JinaReaderError(
        f"Failed to fetch Markdown (status {resp.status_code}) from {jina_url}. "
        f"GitHub fallback also failed. Response snippet: {snippet}"
    )
