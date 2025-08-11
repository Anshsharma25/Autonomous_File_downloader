# # main.py

# from agents.planner_agent import plan_task
# from agents.navigator_agent import navigate_site
# from agents.downloader_agent import decide_download_action
# from tools.browser_tool import build_raw_github_url, extract_links_from_url
# from tools.file_utils import download_file, download_from_github_api

# EXTENSIONS = ('.pdf', '.csv', '.txt', '.py', '.zip', '.xlsx')

# def run_agentic_pipeline(repo_url: str, filename: str | None, token: str | None, is_private: bool):
#     print("\n🧠 Planning steps...")
#     print(plan_task(f"Download '{filename or 'ALL FILES'}' from '{repo_url}'"))

#     if "github.com" in repo_url:
#         owner_repo = "/".join(repo_url.rstrip("/").split("/")[-2:]).lower()
#         print(f"\n🔐 {'Private' if is_private else 'Public'} GitHub repo detected.")
#         try:
#             paths = download_from_github_api(token, owner_repo, filename, verbose=True)
#             for p in paths:
#                 print("✅ Downloaded:", p)
#         except Exception as e:
#             print("❌ GitHub fetch error:", e)
#         return

#     if repo_url.lower().endswith(EXTENSIONS):
#         print(f"\n📥 Downloading direct link: {repo_url}")
#         try:
#             print("✅ Downloaded:", download_file(repo_url))
#         except Exception as e:
#             print("❌ Direct download failed:", e)
#         return

#     print(f"\n🌐 Scraping webpage: {repo_url}")
#     links = extract_links_from_url(repo_url)
#     parsed = navigate_site("\n".join(links))
#     print("\n🔍 Parsed links:\n", parsed)
#     print("\n📥 Deciding what to download...")
#     for link in decide_download_action(parsed).splitlines():
#         link = link.strip()
#         if not link:
#             continue
#         if "github.com" in link and "/blob/" in link:
#             fp = link.split("/blob/")[-1]
#             link = build_raw_github_url(link, fp)
#         try:
#             print("✅ Downloaded:", download_file(link))
#         except Exception as e:
#             print("❌ Failed:", link, e)

# if __name__ == "__main__":
#     print("🔐 GitHub Auth / Repo Download")
#     _ = input("Email (optional): ")
#     _ = input("Password (ignored): ")
#     token = input("Personal Access Token: ").strip() or None
#     is_private = input("Private repo? (y/n): ").strip().lower().startswith("y")
#     url = input("Repo URL or direct file link: ").strip()
#     if any(url.lower().endswith(ext) for ext in EXTENSIONS):
#         fname = url.split("/")[-1]
#     else:
#         fname = input("Filename to download (leave blank for all): ").strip() or None
#     run_agentic_pipeline(url, fname, token, is_private)
# main.py
from playwright.sync_api import sync_playwright
from playwright_login import login_and_go_to_inbox
from download_attachments import download_all_attachments

if __name__ == "__main__":
    print("[INFO] Starting automated email fetcher...")

    with sync_playwright() as p:
        browser, page = login_and_go_to_inbox(p)

        # Step 2: Download all attachments while browser stays open
        download_all_attachments()

        # Step 3: Close browser after download is done
        browser.close()
