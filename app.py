from flask import Flask, request, jsonify
import os

app = Flask(__name__)
appointments = []
doctors = [{"id": "D1", "name": "Dr. Priya", "specialization": "Cardiology"}]

@app.route('/')
def home():
    return jsonify({"message": "Hospital Appointment API Running!"})

@app.route('/doctors', methods=['GET'])
def get_doctors():
    return jsonify(doctors)

@app.route('/appointments', methods=['GET'])
def get_appointments():
    return jsonify(appointments)

@app.route('/appointments', methods=['POST'])
def book():
    data = request.get_json()
    # Input checks
    if not data or "doctor_id" not in data or "patient_name" not in data or "date" not in data or "slot" not in data:
        return jsonify({"error": "Missing fields! Need doctor_id, patient_name, date, slot"}), 400
    # Edge case: duplicate check
    for a in appointments:
        if a["doctor_id"] == data["doctor_id"] and a["date"] == data["date"] and a["slot"] == data["slot"]:
            return jsonify({"error": "Slot already booked!"}), 409
    new_app = {"id": len(appointments)+1, **data, "status": "Booked"}
    appointments.append(new_app)
    return jsonify(new_app), 201

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port, debug=False)
