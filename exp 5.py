
description = input("Enter threat intelligence report description: ").lower()

audience = input("Enter intended audience: ").lower()

strategic = [
    "business risk", "long-term", "investment",
    "executive", "cyber strategy", "management"
]

tactical = [
    "attack techniques", "mitre", "attacker methods",
    "malware behavior", "security controls"
]

operational = [
    "ip address", "incident", "attack alert",
    "malicious domain", "active attack", "log"
]

strategic_score = sum(word in description or word in audience
                      for word in strategic)

tactical_score = sum(word in description or word in audience
                     for word in tactical)

operational_score = sum(word in description or word in audience
                        for word in operational)

if strategic_score >= tactical_score and strategic_score >= operational_score and strategic_score > 0:
    print("Report Classification: STRATEGIC")

elif tactical_score >= operational_score and tactical_score > 0:
    print("Report Classification: TACTICAL")

elif operational_score > 0:
    print("Report Classification: OPERATIONAL")

else:
    print("Classification: GENERAL THREAT INTELLIGENCE")
