from flask import Flask, render_template, request
from datetime import datetime

app = Flask(__name__)


def calculate_birthday_details(dob_str, name=None):
    dob = datetime.strptime(dob_str, "%Y-%m-%d")
    today = datetime.now()

    # Age calculation
    age_years = (
        today.year - dob.year - ((today.month, today.day) < (dob.month, dob.day))
    )
    age_days = (today - dob).days
    age_seconds = int((today - dob).total_seconds())
    age_minutes = age_seconds // 60
    age_hours = age_minutes // 60

    # Next birthday
    next_birthday = datetime(year=today.year, month=dob.month, day=dob.day)
    if next_birthday < today:
        next_birthday = datetime(year=today.year + 1, month=dob.month, day=dob.day)

    time_to_next = next_birthday - today
    days_left = time_to_next.days
    seconds_left = time_to_next.seconds
    hours_left = seconds_left // 3600
    minutes_left = (seconds_left % 3600) // 60
    seconds_left = seconds_left % 60

    # Progress (from last birthday to next)
    last_birthday = datetime(year=next_birthday.year - 1, month=dob.month, day=dob.day)
    total_year_duration = (next_birthday - last_birthday).total_seconds()
    elapsed = (today - last_birthday).total_seconds()
    progress = (elapsed / total_year_duration) * 100

    return {
        "dob": dob_str,
        "name": name,
        "age_years": age_years,
        "age_days": age_days,
        "age_hours": age_hours,
        "age_minutes": age_minutes,
        "age_seconds": age_seconds,
        "days_left": days_left,
        "hours_left": hours_left,
        "minutes_left": minutes_left,
        "seconds_left": seconds_left,
        "progress": round(progress, 2),
        "is_birthday": today.month == dob.month and today.day == dob.day,
    }


@app.route("/", methods=["GET", "POST"])
def index():
    details = None
    if request.method == "POST":
        dob = request.form["dob"]
        name = request.form.get("name", "")
        details = calculate_birthday_details(dob, name)
    return render_template("index.html", details=details)


if __name__ == "__main__":
    app.run(debug=True)
