# Lab 03 Exercise 1: Pixel Brightness Check
def count_bright_spots(grayscale_value):
    count = 0
    for i in range(1, len(grayscale_value) - 1):
        if grayscale_value[i] > grayscale_value[i + 1]:
            if grayscale_value[i] > grayscale_value[i - 1]:
                count += 1
    return count



