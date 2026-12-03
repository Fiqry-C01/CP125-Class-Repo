import math
def time_to_minutes(hour,minutes):
    minutes_parked=(hour * 60) + minutes

    return minutes_parked

def calculate_parking_fee(minutes_parked):
    if minutes_parked <= 15:
        fee = 0
    else:
        extra_hours = math.ceil((minutes_parked - 60) / 60)
        fee = 3 + extra_hours * 2
    if fee > 20:
        fee = 20
    return fee

plate1 = "WXY 1234"
minutes_parked1 = time_to_minutes(0,12)
fee1 = calculate_parking_fee(minutes_parked1)
print(f"{plate1}: {minutes_parked1} min, RM{fee1:.2f}")

plate2 = "BKT 88"
minutes_parked2 = time_to_minutes(2,30)
fee2 = calculate_parking_fee(minutes_parked2)
print(f"{plate2}: {minutes_parked2} min, RM{fee2:.2f}")

plate3 = "SAB 7701"
minutes_parked3 = time_to_minutes(11,25)
fee3 = calculate_parking_fee(minutes_parked3)
print(f"{plate3}: {minutes_parked3} min, RM{fee3:.2f}")