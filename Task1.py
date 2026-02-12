import datetime

def get_days_from_today(date_str):
    try:
        target_date = datetime.datetime.strptime(date_str, "%Y-%m-%d").date()
        today = datetime.date.today()
        delta = today - target_date
        return delta.days
    except ValueError:
        return ValueError("Date and time must be in the format of YYYY-MM-DD")

print(get_days_from_today("2026-02-01"))
print(get_days_from_today("2026-03-01"))