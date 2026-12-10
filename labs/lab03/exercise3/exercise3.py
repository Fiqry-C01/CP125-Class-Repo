# Lab 03 Exercise 3: Cinema Seat Finder
def has_adjacent_seats(rows):
    for i in range (len(rows) - 1):
        if rows[i] == 0 and rows [i + 1] == 0:
            return True
    return False

