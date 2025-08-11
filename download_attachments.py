import os
import imaplib
import email
from email.header import decode_header
from dotenv import load_dotenv

load_dotenv()

IMAP_HOST = os.getenv("IMAP_HOST")
IMAP_PORT = int(os.getenv("IMAP_PORT"))
EMAIL_ACCOUNT = os.getenv("EMAIL")
PASSWORD = os.getenv("PASSWORD")

def download_all_attachments():
    if not EMAIL_ACCOUNT or not PASSWORD:
        raise ValueError("[ERROR] Email or password missing in .env file for IMAP!")

    print("[INFO] Connecting to mailbox...")
    mail = imaplib.IMAP4_SSL(IMAP_HOST, IMAP_PORT)
    mail.login(EMAIL_ACCOUNT, PASSWORD)
    mail.select("inbox")

    _, search_data = mail.search(None, "ALL")
    email_ids = search_data[0].split()

    os.makedirs("downloads", exist_ok=True)

    for num in email_ids:
        _, msg_data = mail.fetch(num, "(RFC822)")
        raw_email = msg_data[0][1]
        msg = email.message_from_bytes(raw_email)

        for part in msg.walk():
            if part.get_content_disposition() == "attachment":
                filename = part.get_filename()
                if filename:
                    filepath = os.path.join("downloads", filename)
                    with open(filepath, "wb") as f:
                        f.write(part.get_payload(decode=True))
                    print(f"[DOWNLOADED] {filename}")

    mail.logout()
    print("[SUCCESS] All attachments downloaded!")

if __name__ == "__main__":
    download_all_attachments()