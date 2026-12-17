# Lab 04 Exercise 1: Above the Class Average
def count_above_average(lists):
    if len(lists) > 0:
        average = (sum(lists) / len(lists))
    achiever = 0
    for i in lists:
        if i > average:
            achiever += 1
    return (achiever)


