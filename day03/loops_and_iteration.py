# ============================================
# Python loops — from scratch
# Python has for and while
# Python does NOT have do-while
# (you can simulate it but it's rarely needed)
# ============================================
from day01.automation_variables import max_retry

# ============================================
# FOR LOOP — Python style
# Unlike Java/TS, Python for loop always
# iterates OVER a collection or range
# There is no index-based for(i=0;i<n;i++) in Python
# Use range() to get index-based behaviour
# ============================================

print("=== Running test steps ===")
for step in range(1,6): #range(1,6) = 1,2,3,4,5
    print(f"Executing step {step} of 5")

# range() explained:
# range(5)      → 0, 1, 2, 3, 4        (start=0 default)
# range(1, 6)   → 1, 2, 3, 4, 5        (start=1, stop=6)
# range(0, 10, 2) → 0, 2, 4, 6, 8      (step=2)
# range(10, 0, -1) → 10, 9, 8...1      (countdown)

# ============================================
# FOR-EACH style — iterate a list directly
# Python's for loop is always for-each style
# ============================================

browsers: list[str] = ["chrome", "firefox", "safari"]

print("\n=== Cross-Browser Execution ===")
for browser in browsers:
    print(f"Running test on {browser}")

# ============================================
# ENUMERATE — when you need index AND value
# Python equivalent of for(int i=0; i<list.size(); i++)
# ============================================

print("\n === Tests with Index ===")
test_cases: list[str] = ["TC001", "TC002", "TC003", "TC004"]

for index, tc in enumerate(test_cases):
    print(f"[{index + 1 }] Running {tc} ")


# enumerate() gives you (index, value) pairs
# index starts at 0 by default
# enumerate(list, start=1) starts at 1

# ============================================
# WHILE LOOP — retry mechanism
# Same concept as Java/TypeScript
# ============================================

print("\n === Retry Mechanisms ===")
max_retry: int = 3
attempt: int = 0
test_pass: bool = False

while attempt < max_retry and not test_pass:
    attempt += 1 # Python uses += not ++
    print(f"Attempt {attempt} of {max_retry}")

    # Simulates test passing on 3rd attempt
    if attempt == 3:
        test_pass = True
        print(f"Test passed on attempt =>  {attempt}")
    else:
        print(f"Test Failed - retrying...")

if not test_pass:
    print(f"Test FAILED after {max_retry} attempts")

    # Note: Python has no ++ operator
    # Use += 1 instead of attempt++

    # ============================================
    # LIST COMPREHENSION — Python superpower
    # One-line way to create a filtered/transformed list
    # Equivalent to TypeScript's map() and filter()
    # ============================================

test_results = [
    {"name": "TC001", "status": "passed", "duration": 1200},
    {"name": "TC002", "status": "failed", "duration": 3400},
    {"name": "TC003", "status": "passed", "duration": 980},
    {"name": "TC004", "status": "failed", "duration": 2100},
    {"name": "TC005", "status": "passed", "duration": 1500},
]
# filter — get failed tests
# [item for item in list if condition]

failed_tests = [t for t in test_results if t["status"] == "failed"]
print(f"\n=== Failed Tests ===")
for t in failed_tests:
    print(t["name"])


# map — extract just names
# [expression for item in list]
test_names = [t["name"] for t in test_results]
print("\n=== All Test Names ===")
print(test_names)

# filter + map combined — names of failed tests only
failed_names = [t["name"] for t in test_results
                if t["status"]== "failed"]
print("\n=== Failed Tests ===")
print(failed_names)

# ============================================
# BREAK and CONTINUE — same concept as Java/TS
# ============================================

print("\n=== Stop of first failure ===")
for test in test_results:
    if test["status"] == "failed":
        print(f"Stopping at first failure: {test['name']}")
        break
    print(f"{test['name']} passed")

print("\n=== Skip flaky Tests ===")
all_tests: list[str] = ["TC001", "TC002", "TC003_FLAKY", "TC004"]

for tc in all_tests:
    if "FLAKY" in tc:
        print(f"Skipping known flaky :  {tc}")
        continue
    print(f"Running: {tc}")

# ============================================
# ZIP — iterate two lists together
# Very useful for pairing test data
# ============================================

print("\n=== Paired test data ===")
usernames: list[str] = ["admin@test.com", "user@test.com", "guest@test.com"]
passwords: list[str] = ["Admin@123", "User@123", "Guest@123"]

for username, password in zip(usernames, passwords):
    print(f"Testing login: {username} / {password}")