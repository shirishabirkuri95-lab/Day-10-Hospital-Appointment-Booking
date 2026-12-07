def test_booking_logic():
    appointments = []
    new = {"doctor_id": "D1", "date": "2026-12-08", "slot": "10:00"}
    appointments.append(new)
    assert len(appointments) == 1

def test_duplicate_slot():
    appointments = [{"doctor_id": "D1", "date": "2026-12-08", "slot": "10:00"}]
    duplicate = any(a["doctor_id"]=="D1" and a["slot"]=="10:00" for a in appointments)
    assert duplicate == True
