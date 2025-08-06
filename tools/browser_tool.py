# tools/browser_tool.py

import requests
from bs4 import BeautifulSoup
from urllib.parse import urlparse

def extract_links_from_url(url: str) -> list[str]:
    """
    Fetches all href links from the given webpage URL.
    Returns a list of link URLs.
    """
    try:
        r = requests.get(url)
        r.raise_for_status()
        soup = BeautifulSoup(r.text, 'html.parser')
        return [a['href'] for a in soup.find_all('a', href=True)]
    except Exception:
        return []


def get_github_default_branch(repo_url: str) -> str:
    """
    Scrapes GitHub repo page for the default branch name (e.g., 'main', 'master').
    Falls back to 'main'.
    """
    try:
        r = requests.get(repo_url)
        r.raise_for_status()
        soup = BeautifulSoup(r.text, 'html.parser')
        meta = soup.find('meta', {'name': 'octolytics-dimension-repository_default_branch'})
        if meta and meta.get('content'):
            return meta['content']
    except Exception:
        pass
    return 'main'


def build_raw_github_url(github_url: str, filepath: str) -> str | None:
    """
    Constructs the raw.githubusercontent.com URL for a given GitHub repo URL and file path.

    Handles URL forms:
      - https://github.com/user/repo
      - https://github.com/user/repo/tree/branch/subdir1/subdir2
      - https://github.com/user/repo/blob/branch/path/to/file

    filepath is the relative path within the repo (e.g., 'sample.py' or 'subdir/sample.py').

    Returns the raw URL or None.
    """
    parsed = urlparse(github_url)
    parts = parsed.path.strip('/').split('/')
    if len(parts) < 2:
        return None
    user, repo = parts[0], parts[1]

    # Determine branch and optional path prefix from URL
    branch = None
    path_prefix = []
    if len(parts) >= 4 and parts[2] in ('blob', 'tree'):
        branch = parts[3]
        # Any subsequent parts represent a path prefix
        if len(parts) > 4:
            path_prefix = parts[4:]
    else:
        branch = get_github_default_branch(github_url)

    # Combine prefix and filepath
    full_path = '/'.join(path_prefix + [filepath]) if path_prefix else filepath

    # Construct raw URL
    return f"https://raw.githubusercontent.com/{user}/{repo}/{branch}/{full_path}"
