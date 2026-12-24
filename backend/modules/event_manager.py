
import sys
from pathlib import Path

# Add backend folder to Python import path
BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))

# Import database functions
from database.database import initialize_database, get_all_events


def display_events():

    # Initialize database
    initialize_database()

    # Retrieve all events
    events = get_all_events()

    print("\n================================")
    print(" CCTV SURVEILLANCE EVENT HISTORY")
    print("================================")

    if not events:
        print("No surveillance events found.")
        return

    for event in events:

        print("\nEvent ID:", event[0])
        print("Event Type:", event[1])
        print("Camera ID:", event[2])
        print("Timestamp:", event[3])
        print("Description:", event[4])
        print("Evidence Image:", event[5])

        print("--------------------------------")


if __name__ == "__main__":

    display_events()
