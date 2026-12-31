
from urllib.parse import urlparse
import ipaddress

url = input("Enter a URL: ")

if "://" not in url:
    url = "http://" + url

parsed = urlparse(url)
domain = parsed.hostname or ""

suspicious_words = [
    "login", "verify", "update",
    "banking", "password", "secure"
]

indicators = []

# Check suspicious keywords
if any(word in url.lower() for word in suspicious_words):
    indicators.append("Suspicious keywords detected")

# Check IP-based domain
try:
    ipaddress.ip_address(domain)
    indicators.append("IP-based domain detected")
except ValueError:
    pass

# Check excessive subdomains
if len(domain.split(".")) > 3:
    indicators.append("Excessive subdomains detected")

# Check for HTTP
if parsed.scheme == "http":
    indicators.append("Unencrypted HTTP connection")

print("\nURL:", url)

if indicators:
    print("Warning: Suspicious URL detected!")

    for item in indicators:
        print("-", item)
else:
    print("No common phishing indicators detected.")

print("\nURL analysis completed.")
