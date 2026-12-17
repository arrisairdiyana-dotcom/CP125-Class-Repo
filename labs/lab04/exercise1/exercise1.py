# Lab 04 Exercise 1: Above the Class Average
def count_above_average(marks):
    
    if len(marks) == 0:
        return 0
    
    average = (sum(marks)) / len((marks))
    
    counter = 0

    for item in marks:
        if marks > average :
            counter +=1 

    return counter
