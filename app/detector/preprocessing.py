
import re
from html import unescape
from urllib.parse import urlparse


def clean_email_text(text):
    if not isinstance(text, str):
        return ""

    text = unescape(text)
    text = re.sub(r"<[^>]+>", " ", text)
    text = text.lower()
    text = re.sub(r"\s+", " ", text)
    text = text.strip()

    return text


def extract_urls(text):
    if not isinstance(text, str):
        return []

    url_pattern = r"https?://[^\s<>\"']+|www\.[^\s<>\"']+"

    urls = re.findall(url_pattern, text, flags=re.IGNORECASE)

    cleaned_urls = []

    for url in urls:
        url = url.rstrip(".,;:!?)]}")

        if url:
            cleaned_urls.append(url)

    return cleaned_urls


def extract_domains(urls):
    domains = []

    for url in urls:
        normalized_url = url

        if url.lower().startswith("www."):
            normalized_url = "http://" + url

        try:
            domain = urlparse(normalized_url).hostname

            if domain:
                domains.append(domain.lower())

        except ValueError:
            continue

    return domains


def prepare_email_for_ml(subject, body):
    combined_text = f"{subject} {body}"

    return clean_email_text(combined_text)
