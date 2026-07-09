# ============================================
# Python — NO type declaration needed
# Just write: variable_name = value
# Python figures out the type automatically
# ============================================

# NOTE: Python uses snake_case — words separated by underscore
# Java uses camelCase — words joined with capital letter
# base_url (Python) vs baseURL (Java) — same concept, different style

# ============================================
# STRING — use quotes (single or double, both work)
# ============================================

base_url = "https://www.google.com"
browser_name = "chrome"
username = "admin"
password = "admin123"

# ============================================
# INTEGER — whole numbers, no decimal
# ============================================

timeout = 30
max_retry = 3
browser_port = 4444

# ============================================
# FLOAT — numbers with decimal point
# (Python does not have separate double type like Java)
# ============================================

polling_interval = 0.5

# ============================================
# BOOLEAN — True or False
# IMPORTANT: Capital T and F — unlike Java's lowercase true/false
# ============================================

headless = True
take_screenshot = True
parallel_execution = False

# ============================================
# TYPE HINTS — optional but strongly recommended
# Format: variable_name: type = value
# This is the professional way to write Python in frameworks
# ============================================

base_url: str = "https://www.google.com"
timeout: int =  30
headless: bool = True
polling_interval: float = 0.5


# ============================================
# NONE — Python's version of null
# Write None with capital N
# ============================================

auth_token: str | None = None
# Python 3.10+ syntax for "str or None"

# ============================================
# CONSTANTS — Python has NO const keyword
# Convention: write in ALL_CAPS to signal "treat this as constant"
# Python does NOT enforce this — it is just a naming agreement
# ============================================

MAX_RETRY: int = 3
APP_NAME: str = "MyAutomationApp"
BASE_URL: str = "https://www.google.com"

# ============================================
# F-STRINGS — Python's clean way to build strings
# Put f before the quote, then use { } for variables
# Same idea as TypeScript's template literals ${ }
# ============================================

print(f"Browser: {browser_name}")
print(f"URL: {base_url}")
print(f"Timeout: {timeout}s, Headless: {headless}")

# ============================================
# NONE CHECK — always check before using a variable that could be None
# Use "is not None" — not "!= None" — this is the Pythonic way
# ============================================

if auth_token is not None:
    print(f"Token length: {len(auth_token)}")
else:
    print("No Token = login required")

# ============================================
# type() — check what type Python assigned
# Useful for debugging — no equivalent needed in Java/TS
# ============================================

print(type(base_url))
print(type(timeout))
print(type(headless))
print(type(polling_interval))
print(type(auth_token))
