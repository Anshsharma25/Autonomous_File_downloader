# main.py

from agents.planner_agent import plan_task
from agents.navigator_agent import navigate_site
from agents.downloader_agent import decide_download_action
from tools.browser_tool import build_raw_github_url,extract_links_from_url
from tools.file_utils import download_file

# supported extensions
EXTENSIONS = ('.pdf', '.csv', '.txt', '.py', '.zip', '.xlsx')

def run_agentic_pipeline(repo_url: str, filename: str):
    user_goal = f"Download file '{filename}' from '{repo_url}'"
    print("\n🧠 Planning steps...")
    steps = plan_task(user_goal)
    print(steps)

    # Case 1: GitHub repo
    if "github.com" in repo_url:
        print(f"\n🌐 Resolving GitHub raw URL for '{filename}'...")
        raw_url = build_raw_github_url(repo_url, filename)
        print("🔗 Raw URL:", raw_url)
        if raw_url:
            print("\n📥 Downloading from GitHub...")
            try:
                path = download_file(raw_url)
                print("✅ Downloaded to:", path)
            except Exception as e:
                print("❌ Download failed:", e)
        else:
            print("❌ Could not build raw URL.")
        return

    # Case 2: Direct file link
    if repo_url.lower().endswith(EXTENSIONS):
        print(f"\n📥 Downloading direct link: {repo_url}")
        try:
            path = download_file(repo_url)
            print("✅ Downloaded to:", path)
        except Exception as e:
            print("❌ Download failed:", e)
        return

    # Otherwise, treat as generic webpage: navigate, parse, decide, download
    print(f"\n🌐 Navigating to webpage for: {repo_url}")
    links = extract_links_from_url(repo_url)
    parsed = navigate_site("\n".join(links))
    print("\n🔍 Parsed links:\n", parsed)

    print("\n📥 Deciding what to download...")
    file_links = decide_download_action(parsed)
    for link in file_links.split("\n"):
        link = link.strip()
        if not link:
            continue
        # auto-convert GitHub blob links
        if "github.com" in link and "/blob/" in link:
            # extract filename
            filename = link.split("/blob/")[-1]
            raw = build_raw_github_url(link, filename)
            link = raw
        try:
            path = download_file(link)
            print("✅ Downloaded:", path)
        except Exception as e:
            print("❌ Failed:", link, e)

if __name__ == "__main__":
    repo_url = input("Enter GitHub repo URL or direct file link: ").strip()
    # If direct link: repo_url itself includes filename
    if any(repo_url.lower().endswith(ext) for ext in EXTENSIONS):
        filename = repo_url.split("/")[-1]
    else:
        filename = input("Enter the filename to download (e.g., README.md): ").strip()
    run_agentic_pipeline(repo_url, filename)
