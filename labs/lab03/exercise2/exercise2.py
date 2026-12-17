# Lab 03 Exercise 2: Subway Station Hop Counter
def find_station(stations,stations_name):
    for i in range(len(stations)):
        if stations[i] == stations_name:
            return i
    return -1

def count_stops(stations, starting_station , ending_station):
    start = find_station(stations,starting_station)
    end = find_station(stations,ending_station)
    if start == -1 or end == -1:
        return -1
    elif start >= end :
        return start - end
    return end - start
