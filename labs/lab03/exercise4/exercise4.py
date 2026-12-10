# Lab 03 Exercise 4: Weather Trend Analyzer
def has_warming_trend(daily_temp):
    for i in range (len(daily_temp) - 2):
        if daily_temp[i] < daily_temp[i + 1]:
            if daily_temp[i + 1] < daily_temp[i + 2]:
                return True
    return False

