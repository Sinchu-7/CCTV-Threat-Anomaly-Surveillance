
from flask import Flask, jsonify, request
from flask_cors import CORS
import sys
from pathlib import Path

# Add backend folder to Python import path
BASE_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(BASE_DIR))

# Import database functions
from database.database import (
    initialize_database,
    insert_event,
    get_all_events
)


# Create Flask application
app = Flask(__name__)

# Enable frontend-backend communication
CORS(app)

# Initialize database
initialize_database()


# Home API
@app.route("/")
def home():

    return jsonify({
        "project": "CCTV Threat & Anomaly Surveillance System",
        "message": "Backend is running successfully!",
        "status": "Active"
    })


# Health check API
@app.route("/api/health")
def health():

    return jsonify({
        "status": "success",
        "message": "CCTV Surveillance API is working!"
    })


# Retrieve all surveillance events
@app.route("/api/events", methods=["GET"])
def get_events():

    events = get_all_events()

    event_list = []

    for event in events:

        event_list.append({
            "id": event[0],
            "event_type": event[1],
            "camera_id": event[2],
            "timestamp": event[3],
            "description": event[4],
            "image_path": event[5]
        })

    return jsonify({
        "status": "success",
        "total_events": len(event_list),
        "events": event_list
    })


# Retrieve a particular event by ID
@app.route("/api/events/<int:event_id>", methods=["GET"])
def get_event(event_id):

    events = get_all_events()

    for event in events:

        if event[0] == event_id:

            return jsonify({
                "status": "success",
                "event": {
                    "id": event[0],
                    "event_type": event[1],
                    "camera_id": event[2],
                    "timestamp": event[3],
                    "description": event[4],
                    "image_path": event[5]
                }
            })

    return jsonify({
        "status": "error",
        "message": "Event not found"
    }), 404


# Add a new surveillance event
@app.route("/api/events", methods=["POST"])
def add_event():

    data = request.get_json(silent=True)

    if not data:
        return jsonify({
            "status": "error",
            "message": "JSON request body is required"
        }), 400

    event_type = data.get("event_type")
    description = data.get("description")

    if not event_type or not description:
        return jsonify({
            "status": "error",
            "message": "event_type and description are required"
        }), 400

    camera_id = data.get("camera_id", "CAM_01")
    image_path = data.get("image_path")

    insert_event(
        event_type=event_type,
        camera_id=camera_id,
        description=description,
        image_path=image_path
    )

    return jsonify({
        "status": "success",
        "message": "Surveillance event saved successfully!"
    }), 201


# Run Flask server
if __name__ == "__main__":

    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True
    )
