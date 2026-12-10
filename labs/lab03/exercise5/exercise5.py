# Lab 03 Exercise 5: Race Overtake Detector
def find_position (checkpoint_list,car_num):
    for i in range (len(checkpoint_list)):
        if car_num == checkpoint_list[i]:
            return i

def did_overtake (checkpoint_1,checkpoint_2,car_number1,car_number2):
    car1_before = find_position (checkpoint_1,car_number1)
    car2_before = find_position (checkpoint_1,car_number2)
    car1_after =  find_position (checkpoint_2,car_number1)
    car2_after =  find_position (checkpoint_2,car_number2)
    if car1_before > car2_before and car1_after < car2_after:
        return True
    return False