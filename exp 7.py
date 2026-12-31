
# Sample raw log data
raw_logs = [
    "2026-12-31 INFO User login successful",
    "2026-12-31 ERROR Database connection failed",
    "2026-12-31 WARNING Multiple login attempts",
    "2026-12-31 INFO File accessed",
    "2026-12-31 ERROR Unauthorized access detected"
]

# Logstash-style parsing
events = []

for log in raw_logs:
    parts = log.split(" ", 2)

    event = {
        "date": parts[0],
        "level": parts[1],
        "message": parts[2]
    }

    events.append(event)

print("LOGSTASH - Parsed Events")

for event in events:
    print(event)

# Elasticsearch-style indexing
index = {}

for i, event in enumerate(events):
    index[i] = event

print("\nELASTICSEARCH - Indexed Events")

for key, value in index.items():
    print("Document", key, ":", value)

# Kibana-style aggregation
summary = {}

for event in index.values():
    level = event["level"]

    if level not in summary:
        summary[level] = 0

    summary[level] += 1

print("\nKIBANA - Log Summary")

for level, count in summary.items():
    print(level, ":", count)

print("\nELK Stack Simulation Completed")
