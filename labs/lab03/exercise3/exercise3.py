# Lab 03 Exercise 3: Cinema Seat Finder
def has_adjacent_seats(seat_available):
    for i in range(len(seat_available) -1):
        if seat_available [i] == 0 and seat_available [i+1]== 0 :
            return True
    return False