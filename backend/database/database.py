
import sqlite3
from pathlib import Path
from datetime import datetime


# Database file location
BASE_DIR = Path(__file__).resolve().parent
DATABASE_PATH = BASE_DIR / "surveillance.db"


# Create database and events table
def initialize_database():

    connection = sqlite3.connect(DATABASE_PATH)
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS events (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            event_type TEXT NOT NULL,
            camera_id TEXT,
            timestamp TEXT NOT NULL,
            description TEXT,
            image_path TEXT
        )
    """)

    connection.commit()
    connection.close()

    print("SQLite Database Created Successfully!")
    print("Events Table Ready!")


# Insert a surveillance event
def insert_event(event_type, camera_id, description, image_path=None):

    connection = sqlite3.connect(DATABASE_PATH)
    cursor = connection.cursor()

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    cursor.execute("""
        INSERT INTO events
        (event_type, camera_id, timestamp, description, image_path)
        VALUES (?, ?, ?, ?, ?)
    """, (event_type, camera_id, timestamp, description, image_path))

    connection.commit()
    connection.close()

    print("Event Saved Successfully!")


# Retrieve all surveillance events
def get_all_events():

    connection = sqlite3.connect(DATABASE_PATH)
    cursor = connection.cursor()

    cursor.execute("""
        SELECT * FROM events
        ORDER BY id DESC
    """)

    events = cursor.fetchall()

    connection.close()

    return events


# Main program
if __name__ == "__main__":

    initialize_database()

    print("Database is ready for surveillance events!")
