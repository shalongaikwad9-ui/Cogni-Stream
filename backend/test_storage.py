from app.services.json_storage import get_all_data

data = get_all_data()

print("COGNISTREAM DATA STORAGE TEST")
print("-----------------------------")
print("Total Events:", len(data["events"]))
print("Total Commits:", len(data["commits"]))
print("Total Messages:", len(data["messages"]))

print("\nJSON Storage Working Successfully!")
