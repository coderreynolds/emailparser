from email import policy
from email.parser import BytesParser
from email.utils import parsedate_to_datetime

def parse_email(file_path: str) -> dict:
    """
    Parse a .eml file and return key fields as a dictionary.
    Normalizes the date to ISO 8601 format and extracts attachments.
    """
    with open(file_path, "rb") as f:
        msg = BytesParser(policy=policy.default).parse(f)

    # Parse and normalize date
    raw_date = msg.get("date")
    iso_date = None
    if raw_date:
        try:
            iso_date = parsedate_to_datetime(raw_date).isoformat()
        except Exception:
            iso_date = raw_date  # fallback if parsing fails

    # Extract attachments (filenames only for now)
    attachments = []
    for part in msg.iter_attachments():
        filename = part.get_filename()
        if filename:
            attachments.append(filename)

    return {
        "from": msg.get("from"),
        "to": msg.get("to"),
        "subject": msg.get("subject"),
        "date": iso_date,
        "body": (
            msg.get_body(preferencelist=("plain", "html")).get_content()
            if msg.get_body()
            else None
        ),
        "attachments": attachments,  # ✅ added
    }
