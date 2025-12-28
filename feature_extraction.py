from urllib.parse import urlparse
import re

# Keywords commonly used in phishing / suspicious URLs
SUSPICIOUS_KEYWORDS = [
    "login", "verify", "bank", "secure",
    "account", "update", "signin",
    "confirm", "password", "payment"
]

def extract_features(url):
    parsed = urlparse(url)
    domain = parsed.netloc.lower()
    path = parsed.path.lower()

    features = {}

    # 1️⃣ URL length
    features["url_length"] = len(url)

    # 2️⃣ Domain length
    features["domain_length"] = len(domain)

    # 3️⃣ HTTPS usage
    features["https"] = 1 if parsed.scheme == "https" else 0

    # 4️⃣ Digit count (common in phishing URLs)
    features["digit_count"] = sum(char.isdigit() for char in url)

    # 5️⃣ Special character count
    features["special_char_count"] = len(
        re.findall(r"[^\w:/\.]", url)
    )

    # 6️⃣ Count suspicious keywords
    features["suspicious_keywords"] = sum(
        1 for keyword in SUSPICIOUS_KEYWORDS
        if keyword in url.lower()
    )

    # 7️⃣ Subdomain count
    features["subdomain_count"] = max(0, domain.count(".") - 1)

    # 8️⃣ Presence of IP address instead of domain
    features["has_ip"] = 1 if re.match(
        r"^\d{1,3}(\.\d{1,3}){3}$", domain
    ) else 0

    # 9️⃣ Hyphen count in domain
    features["hyphen_count"] = domain.count("-")

    # 🔟 URL path depth
    features["path_depth"] = path.count("/")

    return features
