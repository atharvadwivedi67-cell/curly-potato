student_data = {
    "id1": {"name": "Sara", "class": "V", "subject_integration": "english, science, math"},
    "id2": {"name": "David", "class": "V", "subject_integration": "english, science, math"},
    "id3": {"name": "Sara", "class": "V", "subject_integration": "english, science, math"},
    "id4": {"name": "Dravid", "class": "V", "subject_integration": "english, science, math"},
    "id5": {"name": "Surya", "class": "V", "subject_integration": "english, science, math"}
}

result = {}
seen = set()

for student_id, details in student_data.items():
    unique_key = ( details["name"], details["class"])
    if unique_key not in seen:
        result[student_id] = student_id
        seen.add(unique_key)
        result[student_id] = details

for k, v in result.items():
    print(k, ":", v)
    