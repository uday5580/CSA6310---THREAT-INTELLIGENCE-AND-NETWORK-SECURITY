
scenario = input("Enter the business scenario: ").lower()

if any(word in scenario for word in ["bank", "banking", "payment", "transaction", "atm"]):
    print("Threat Intelligence Area: Banking Fraud Prevention")

elif any(word in scenario for word in ["hospital", "healthcare", "patient", "medical"]):
    print("Threat Intelligence Area: Healthcare Data Protection")

elif any(word in scenario for word in ["shopping", "e-commerce", "online store", "customer order"]):
    print("Threat Intelligence Area: E-Commerce Fraud Prevention")

elif any(word in scenario for word in ["school", "college", "university", "education"]):
    print("Threat Intelligence Area: Educational Data Protection")

else:
    print("Threat Intelligence Area: General Cybersecurity")
