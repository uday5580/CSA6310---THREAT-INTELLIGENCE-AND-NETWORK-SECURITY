
policy = input("Enter security policy content: ").lower()

requirements = {
    "Scope": ["scope", "purpose"],
    "Roles and Responsibilities": ["roles", "responsibilities"],
    "Enforcement": ["enforcement", "penalty"],
    "Review Cycle": ["review", "annual"],
    "Approval Authority": ["approval", "authorized"]
}

missing = []

print("\nSecurity Policy Assessment")

for element, keywords in requirements.items():

    found = any(word in policy for word in keywords)

    if found:
        print(element, ": PRESENT")
    else:
        print(element, ": MISSING")
        missing.append(element)

print("\nAssessment Summary")

if len(missing) == 0:
    print("All governance elements are present.")
else:
    print("Missing Governance Elements:")
    for item in missing:
        print("-", item)
