
from datetime import date, timedelta


def generate_weekly_plan(subjects, daily_hours):

    today = date.today()

    # Create the next 7 days
    days = [
        today + timedelta(days=i)
        for i in range(7)
    ]

    # Track daily study hours
    daily_load = [0] * 7

    schedule = {}

    # Give priority to difficult subjects and closer exams
    difficulty_weight = {
        "Easy": 1,
        "Medium": 2,
        "Hard": 3
    }

    sorted_subjects = sorted(
        subjects,
        key=lambda subject: (
            max(
                0,
                (date.fromisoformat(subject["exam_date"]) - today).days
            ),
            -difficulty_weight.get(subject["difficulty"], 1)
        )
    )

    unallocated_hours = 0

    for subject in sorted_subjects:

        target = subject["target_hours"]

        for _ in range(target):

            # Find days with available study time
            available_days = [
                i for i in range(7)
                if daily_load[i] < daily_hours
            ]

            if not available_days:
                unallocated_hours += 1
                continue

            # Select the day with the least study hours
            selected_day = min(
                available_days,
                key=lambda i: daily_load[i]
            )

            daily_load[selected_day] += 1

            key = (
                days[selected_day],
                subject["name"]
            )

            if key not in schedule:
                schedule[key] = 0

            schedule[key] += 1

    # Prepare final timetable
    result = []

    for (study_day, subject_name), hours in schedule.items():

        result.append({
            "Date": study_day.strftime("%d-%m-%Y"),
            "Day": study_day.strftime("%A"),
            "Subject": subject_name,
            "Study Hours": hours
        })

    return result, unallocated_hours
