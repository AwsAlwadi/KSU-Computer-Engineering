import numpy as np
scores = np.array([72,65,81,55,90,68])
PASS_MARK = 60
bonus = int(input("Enter the number of bonus points:"))
def analyze_scores(scores, bonus= bonus):
    scores = np.array(scores + bonus)
    passing_students = 0
    for score in scores:
        if score >= PASS_MARK:
            passing_students += 1
    total = 0
    for score in scores:
        total += score
    average = total / len(scores)
return scores, average, passing_students
analyze_scores(scores, bonus)