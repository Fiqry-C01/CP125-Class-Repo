# Lab 04 Exercise 2: Judges' Final Score
def calculate_final_score(score):
    average = 0
    if len(score) >= 3:
        score.remove(max(score))
        score.remove(min(score))
        average = sum(score)/len(score)
    return(average)
        