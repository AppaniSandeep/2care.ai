from datetime import datetime

# Fake DB
appointments = []

def handle_action(intent_data, session_id):
    intent = intent_data.get("intent")

    if intent == "book":
        return book_appointment(intent_data)

    elif intent == "cancel":
        return cancel_appointment()

    elif intent == "reschedule":
        return reschedule_appointment()

    return "Sorry, I didn't understand."


def book_appointment(data):
    doctor = data.get("doctor")
    date = data.get("date")
    time = data.get("time")

    if not doctor or not date:
        return "Please provide doctor and date."

    appointment = {
        "doctor": doctor,
        "date": date,
        "time": time or "10:00 AM"
    }

    appointments.append(appointment)

    return f"Appointment booked with {doctor} on {date} at {appointment['time']}"


def cancel_appointment():
    if appointments:
        appointments.pop()
        return "Your appointment has been cancelled."
    return "No appointments found."


def reschedule_appointment():
    if appointments:
        appointments[-1]["time"] = "2:00 PM"
        return "Your appointment has been rescheduled to 2:00 PM."
    return "No appointment to reschedule."