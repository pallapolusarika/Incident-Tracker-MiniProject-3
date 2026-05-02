import re

NETWORK_PATTERN = re.compile(
    r"\b(\d{1,3}(?:\.\d{1,3}){3}|TCP|UDP|ICMP|VLAN|switch|firewall|DNS|packet loss|network|subnet)\b",
    re.IGNORECASE
)

SECURITY_PATTERN = re.compile(
    r"\b(breach|ransomware|brute-force|malware|phishing|unauthorized|suspicious|login attempts)\b",
    re.IGNORECASE
)

APP_PATTERN = re.compile(
    r"\b(error code|NullPointerException|HTTP-503|503|stack trace|API|application|app|gateway|job failed|checkout)\b",
    re.IGNORECASE
)

CRITICAL_PATTERN = re.compile(
    r"\b(outage|down|breach|ransomware|production|prod|offline)\b",
    re.IGNORECASE
)

HIGH_PATTERN = re.compile(
    r"\b(timeout|failing|unavailable|unreachable|brute-force|503|NullPointerException)\b",
    re.IGNORECASE
)

MEDIUM_PATTERN = re.compile(
    r"\b(slow|degraded|warning|intermittent|packet loss|phishing)\b",
    re.IGNORECASE
)


def detect_type(text: str) -> str:
    if SECURITY_PATTERN.search(text):
        return "security"
    if NETWORK_PATTERN.search(text):
        return "network"
    if APP_PATTERN.search(text):
        return "app"
    return "general"


def detect_severity(text: str) -> str:
    if CRITICAL_PATTERN.search(text):
        return "critical"
    if HIGH_PATTERN.search(text):
        return "high"
    if MEDIUM_PATTERN.search(text):
        return "medium"
    return "low"