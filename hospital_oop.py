# Hospital Appointment Booking - OOP System
from datetime import datetime

class Person:
    def __init__(self, name, phone):
        self.name = name
        self.phone = phone

class Doctor(Person):
    def __init__(self, name, phone, specialization, doctor_id):
        super().__init__(name, phone)
        self.doctor_id = doctor_id
        self.specialization = specialization
        self.available_slots = ["10:00", "11:00", "12:00", "16:00"]

class Patient(Person):
    def __init__(self, name, phone, patient_id, age):
        super().__init__(name, phone)
        self.patient_id = patient_id
        self.age = age

class Appointment:
    def __init__(self, appointment_id, doctor, patient, date, slot):
        self.appointment_id = appointment_id
        self.doctor = doctor
        self.patient = patient
        self.date = date
        self.slot = slot
        self.status = "Booked"

    def cancel(self):
        self.status = "Cancelled"
        return f"Appointment {self.appointment_id} Cancelled"

    def details(self):
        return f"{self.appointment_id} | Dr.{self.doctor.name} ({self.doctor.specialization}) | {self.patient.name} | {self.date} {self.slot} | {self.status}"

class HospitalSystem:
    def __init__(self):
        self.doctors = []
        self.patients = []
        self.appointments = []

    def add_doctor(self, doctor):
        if not doctor.name or not doctor.specialization:
            raise ValueError("Doctor details missing!")
        self.doctors.append(doctor)

    def add_patient(self, patient):
        if patient.age <= 0:
            raise ValueError("Invalid age!")
        self.patients.append(patient)

    def book_appointment(self, doctor_id, patient_id, date, slot):
        doctor = next((d for d in self.doctors if d.doctor_id == doctor_id), None)
        patient = next((p for p in self.patients if p.patient_id == patient_id), None)
        if not doctor or not patient:
            return "Doctor / Patient not found!"
        if slot not in doctor.available_slots:
            return "Slot not available!"
        # Edge case: double booking check
        for a in self.appointments:
            if a.doctor.doctor_id == doctor_id and a.date == date and a.slot == slot and a.status == "Booked":
                return "Already booked! Choose another slot."
        app = Appointment(len(self.appointments)+1, doctor, patient, date, slot)
        self.appointments.append(app)
        return app.details()

# Demo
if __name__ == "__main__":
    h = HospitalSystem()
    h.add_doctor(Doctor("Priya", "99999", "Cardiology", "D1"))
    h.add_patient(Patient("Shirisha", "88888", "P1", 21))
    print(h.book_appointment("D1", "P1", "2026-12-08", "10:00"))
    print(h.book_appointment("D1", "P1", "2026-12-08", "10:00")) # edge case test
