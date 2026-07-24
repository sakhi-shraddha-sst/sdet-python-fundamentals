# ============================================
# Python conditions — from scratch
# Python uses INDENTATION instead of { } braces
# This is the MOST important Python rule
# The code inside if/else MUST be indented
# Standard is 4 spaces — PyCharm does this automatically
# ============================================
from __future__ import annotations

# IF / ELIF / ELSE
# Note: Python uses elif — not else if (Java) or else if (TypeScript)

status_code: int = 404

if status_code == 200:
    print("API Success — proceed with test")
elif status_code == 401:
    print("Unauthorised — check auth token")
elif status_code == 404:
    print("Not found - check endpoint url")
elif status_code == 500:
    print("Server error - raise with dev team")
else:
    print(f"Unexpected status: {status_code}")

# ============================================
# IMPORTANT: Python uses words for logical operators
# not symbols like Java/TypeScript
# Java/TS: &&   Python: and
# Java/TS: ||   Python: or
# Java/TS: !    Python: not
# ============================================

is_logged_in: bool = True
has_admin_role: bool = False
is_headless: bool = True
is_ci_enabled: bool = False

# AND — both must be true

if is_logged_in and has_admin_role:
    print("can access admin dashboard")
else:
    print("Access denied - need login AND admin role")

# OR — at least one must be true
if is_headless or is_ci_enabled:
    print("Running in non-visual mode")

# NOT — flip the boolean

if not has_admin_role:
    print("User is not Admin - skip admin tests")


# ============================================
# TERNARY OPERATOR — Python syntax is different
# Java/TS:  condition ? valueIfTrue : valueIfFalse
# Python:   valueIfTrue if condition else valueIfFalse
# The condition goes IN THE MIDDLE in Python
# ============================================

environment: str = "staging"

base_url: str = (
    "https://app.automation.com"
    if environment == "prod"
    else "https://staging.automation.com"
)
print(f"Running tests on : {base_url}")

# ============================================
# MATCH / CASE — Python 3.10+ equivalent of switch
# Same idea as Java switch, TypeScript switch
# but Python syntax is different
# ============================================

browser: str = "firefox"

match browser.lower():
    case "chrome":
        print("Launching chrome")
    case "firefox":
        print("Launching firefox")
    case "edge":
        print("Launching edge")
    case _:
        print(f"Unknown Browser: {browser} - defaulting to chrome")


# ============================================
# NONE CHECK — Python's null safety
# Always use: is not None
# Never use: != None (works but not Pythonic)
# ============================================

auth_token: str | None = None

# WRONG — will throw AttributeError if token is None
# if auth_token.upper() == "BEARER ABC123": pass

# CORRECT — check None first
if(auth_token is not None and len(auth_token) > 0):
    print(f"Token Present: {auth_token}")
else:
    print("No Token - Login required")


# ============================================
# WALRUS OPERATOR := (Python 3.8+)
# Assigns AND checks in one line
# Useful in automation for checking and using a value
# ============================================

import re

response_body: str = '{"status" : "success", "userid" : 123}'

# Check if pattern found AND use the match result

if match := re.search(r'"UserID: (\d+)', response_body):
    print(f"UserID found: {match.group(1)}")
else:
    print(f"UserID not found")



# ============================================
# CHAINED COMPARISONS — Python only feature
# Very useful for range checks in automation
# ============================================

response_time_ms: int = 850

if 200 <= response_time_ms <= 1000:
    print(f"Response time acceptable: {response_time_ms} ms")
else:
    print(f"Response time out of range: {response_time_ms} ms")
    