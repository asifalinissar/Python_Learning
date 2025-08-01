from Car import Car

car_1 = Car("chevy" , "corvette " , 2021 , "blue")
car_2 = Car("bm", "s8", 2025,"red")

car_1.wheel = 5

Car.wheel = 4

print(car_1.wheel)
print(car_2.wheel)

