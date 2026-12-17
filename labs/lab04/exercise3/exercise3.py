# Lab 04 Exercise 3: Tanks to Refill
def get_tanks_to_refill(lists,capacity):
    average = capacity/ 4
    refill = []
    for i in lists:
        if i < average:
            refill.append(lists.index(i))

    return(refill)