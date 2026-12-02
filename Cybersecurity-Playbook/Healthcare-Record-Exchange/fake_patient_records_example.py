"""Teaching example. Every patient and record below is fictional."""


# These dictionaries hold the demonstration data.
DEMO_PATIENTS = {
    "DEMO-001": {
        "name": "Alex Example",
        "age": 42,
        "visit_reason": "Routine checkup",
        "status": "Waiting",
    },
    "DEMO-002": {
        "name": "Sam Sample",
        "age": 35,
        "visit_reason": "Follow-up visit",
        "status": "Checked in",
    },
}


def get_patient_record(patient_id):
    """Return the fictional record for this ID, or None if it is absent."""
    return DEMO_PATIENTS.get(patient_id)


if __name__ == "__main__":
    # Supply an ID, call the function, and store its answer.
    requested_id = "DEMO-001"
    patient = get_patient_record(requested_id)

    # Display the answer returned by the function.
    if patient is None:
        print("No demonstration record found.")
    else:
        print("FICTIONAL PATIENT — TRAINING DATA")
        print(f"Record ID: {requested_id}")
        print(f"Name: {patient['name']}")
        print(f"Age: {patient['age']}")
        print(f"Reason for visit: {patient['visit_reason']}")
        print(f"Status: {patient['status']}")
