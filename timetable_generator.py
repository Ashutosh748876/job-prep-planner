from datetime import datetime

def generate_plan(subjects, exam_date, study_hours, weak_subjects):

    subjects = [s.strip() for s in subjects.split(",")]
    weak_subjects = [w.strip() for w in weak_subjects.split(",")]

    days_left = (
        datetime.strptime(exam_date, "%Y-%m-%d") - datetime.today()
    ).days

    total_weight = 0
    weights = {}

    for subject in subjects:
        if subject in weak_subjects:
            weights[subject] = 2
        else:
            weights[subject] = 1

        total_weight += weights[subject]

    timetable = {}

    for subject in subjects:
        hours = round(
            (weights[subject] / total_weight) * study_hours,
            2
        )

        timetable[subject] = f"{hours} hrs/day"

    timetable["Revision"] = "Sunday"
    timetable["Mock Test"] = "Saturday"
    timetable["Days Left"] = days_left

    return timetable