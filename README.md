# Day 10 - Hospital Appointment Booking System

## Task 1 - OOP System (hospital_oop.py)
- Person -> Doctor, Patient inheritance
- Appointment class with Book / Cancel
- HospitalSystem with validation, double-booking check, edge cases

## Task 2 - Flask REST API (app.py)
- GET / - API status
- GET /doctors - List doctors
- GET /appointments - List appointments
- POST /appointments - Book appointment (Raw JSON)

## How to Run
pip install -r requirements.txt
python hospital_oop.py
python app.py

## Design Notes
- Input checks for missing fields
- Error handling: 400 for missing, 409 for duplicate slot
- Settings outside code via PORT env variable
