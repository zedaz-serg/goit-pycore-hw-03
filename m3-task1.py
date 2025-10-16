from datetime import datetime

def days_delta(date):
    try:
        from_date = datetime.strptime(date, '%Y-%m-%d').date()
        today_date = datetime.today().date()
        diff = today_date - from_date
        return int(diff.days)
    except ValueError:
        print("Не прийнятний формат дати. Використовуйте 'YYYY-MM-DD'.")