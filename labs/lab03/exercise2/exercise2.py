# Lab 03 Exercise 2: Subway Station Hop Counter
def find_station (station_list,station_name):
    for i in range (len(station_list)):
        if station_name == station_list[i]:
            return i
    return -1

def count_stops(station_list,start_station,end_station):
    for i in range (len(station_list)):
        start_station = find_station (station_list,start_station)
        end_station = find_station (station_list,end_station)
        if start_station != -1 and end_station != -1 :
            return (end_station - start_station)
        return -1
