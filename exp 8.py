
# Define network segments
segments = {
    "Guest": 1,
    "Employee": 2,
    "Server": 3,
    "Database": 4
}

# Define permitted communication
allowed_access = [
    ("Guest", "Guest"),
    ("Employee", "Server"),
    ("Server", "Database")
]

print("NETWORK SEGMENTATION SYSTEM")

print("\nAvailable Segments:")
for segment in segments:
    print("-", segment)

source = input("\nEnter source segment: ")
destination = input("Enter destination segment: ")

if source not in segments or destination not in segments:
    print("\nInvalid network segment.")

elif (source, destination) in allowed_access:
    print("\nACCESS GRANTED")
    print(source, "can communicate with", destination)

else:
    print("\nACCESS DENIED")
    print("Network segmentation blocked unauthorized access.")
    print("Lateral movement prevented!")
