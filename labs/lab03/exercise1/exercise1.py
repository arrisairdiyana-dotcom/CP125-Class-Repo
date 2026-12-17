# Lab 03 Exercise 1: Pixel Brightness Checker
def count_bright_spots(pixels_value):
    counter = 0
    for i in range(len(pixels_value) - 1):
        if pixels_value [i] > pixels_value[i-1] and pixels_value[i] > pixels_value[i+1]:
            counter+=1
    return counter
