from datetime import datetime, timedelta
import random


def calculate_departure():

    now = datetime.now()

    hour = now.hour

    # час пик утром и вечером
    if 7 <= hour <= 10 or 17 <= hour <= 19:
        travel_minutes = random.randint(45, 90)
    else:
        travel_minutes = random.randint(15, 40)

    optimal_delay = random.randint(5, 20)

    departure_time = now + timedelta(minutes=optimal_delay)

    arrival_time = departure_time + timedelta(minutes=travel_minutes)

    return departure_time, arrival_time, travel_minutes