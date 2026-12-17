# Lab 03 Exercise 4: Weather Trend Analyzer
def has_warming_trend(daily_temps):
    for i in range(len(daily_temps) - 2):
        if daily_temps[i+1] > daily_temps[i] and daily_temps [i+2] > daily_temps [i+1]:
            return True 
    return False