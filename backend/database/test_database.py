
from database import initialize_database, insert_event, get_all_events


# Create database table
initialize_database()

# Insert a sample surveillance event
insert_event(
    event_type="Motion Anomaly",
    camera_id="CAM_01",
    description="Unusual motion detected in the CCTV video",
    image_path="evidence/test_snapshot.jpg"
)

# Retrieve saved events
events = get_all_events()

print("\nSaved Surveillance Events")
print("-------------------------")

for event in events:
    print("ID:", event[0])
    print("Event Type:", event[1])
    print("Camera ID:", event[2])
    print("Timestamp:", event[3])
    print("Description:", event[4])
    print("Image Path:", event[5])
    print("-------------------------")
