"""Explainable, rule-based URL risk checks.

This tool only inspects the URL string. It does not visit the website,
download content, or guarantee that a URL is safe or malicious.
"""
import ipaddress
import re
from urllib.parse import urlparse, unquote

SHORTENERS = {
    "bit.ly", "tinyurl.com", "t.co", "goo.gl", "is.gd",
    "buff.ly", "ow.ly", "cutt.ly", "rb.gy", "shorturl.at"
}
SUSPICIOUS_WORDS = {
    "login", "verify", "update", "secure", "account", "banking",
    "password", "signin", "confirm", "wallet", "payment"
}
SUSPICIOUS_TLDS = {".zip", ".mov", ".top", ".xyz", ".click", ".work", ".country"}

def _normalise_url(value: str) -> str:
    value = value.strip()
    if not value:
        raise ValueError("Please enter a URL.")
    if any(ch.isspace() for ch in value):
        raise ValueError("The URL must not contain spaces.")
    if not re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*://", value):
        value = "http://" + value
    parsed = urlparse(value)
    if parsed.scheme.lower() not in {"http", "https"}:
        raise ValueError("Only HTTP and HTTPS URLs can be checked.")
    if not parsed.hostname:
        raise ValueError("Please enter a valid domain or IP address.")
    try:
        # Validate malformed ports and hostnames.
        _ = parsed.port
    except ValueError:
        raise ValueError("The URL contains an invalid port.")
    return value

def scan_url(raw_url: str) -> dict:
    url = _normalise_url(raw_url)
    parsed = urlparse(url)
    host = (parsed.hostname or "").lower().rstrip(".")
    decoded = unquote(url).lower()
    reasons = []
    score = 0

    def flag(points, message):
        nonlocal score
        score += points
        reasons.append({"points": points, "message": message})

    try:
        ipaddress.ip_address(host)
        flag(25, "The hostname is an IP address rather than a conventional domain.")
    except ValueError:
        pass

    if "@" in parsed.netloc:
        flag(25, "The URL contains '@', which can obscure the actual destination.")

    if host in SHORTENERS:
        flag(20, "The domain belongs to a known URL-shortening service.")

    if len(url) > 100:
        flag(10, "The URL is unusually long (over 100 characters).")

    if host.count(".") >= 3:
        flag(10, "The hostname has many subdomains.")

    if "-" in host:
        flag(8, "The hostname contains hyphens, which can be used in lookalike domains.")

    if any(word in decoded for word in SUSPICIOUS_WORDS):
        flag(10, "The URL contains words commonly used in account or payment lures.")

    if any(host.endswith(tld) for tld in SUSPICIOUS_TLDS):
        flag(10, "The domain uses a TLD that deserves additional scrutiny.")

    if parsed.scheme.lower() != "https":
        flag(10, "The URL does not use HTTPS.")

    if re.search(r"%[0-9a-fA-F]{2}", url):
        flag(5, "The URL contains percent-encoded characters.")

    score = min(score, 100)
    if score >= 50:
        level, label = "high", "High risk"
        summary = "This URL has several suspicious characteristics. Avoid entering sensitive information."
    elif score >= 25:
        level, label = "medium", "Potentially suspicious"
        summary = "Some characteristics deserve caution. Verify the destination independently."
    else:
        level, label = "low", "No obvious warning signs"
        summary = "The basic URL checks found few warning signs. This does not prove the website is safe."

    return {
        "input_url": raw_url,
        "normalised_url": url,
        "domain": host,
        "risk_score": score,
        "risk_level": level,
        "risk_label": label,
        "summary": summary,
        "checks_triggered": len(reasons),
        "reasons": reasons,
        "disclaimer": "This is an educational, rule-based checker. It analyzes URL patterns only; it does not verify website ownership, reputation, page content, or safety."
    }
