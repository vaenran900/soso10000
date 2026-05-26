# cars = {'granta': '40','vesta': '30', 'lancer': '60'}

# for brand in cars:
#     print(f"{brand}:{cars[brand]}")
    

# for brand in cars.keys():
#     print(f"{brand}:{cars[brand]}") 

# for speed in cars.values():
#     print(f"скорость:{speed}")

# for brand, speed in cars.items():
#     print(f"{brand} едет со скоростью {speed}км/ч")
cars_speed = {
    'granta': '40',
    'vesta': '30',
    'lancer': '65',
    'camry': '55',
    'focus': '48'
}

first_brand,first_speed = None, -1
second_brand, second_speed = None, -1
 
for brand, speed_str in cars_speed.items():
    speed = int(speed_str)
    if speed >first_speed:
        second_brand,second_speed = first_brand,first_speed
        first_brand, first_speed = brand, speed
    elif speed > second_speed:
        second_brand, second_speed = brand, speed
        print(f"самая быстрая: {first_brand} ({first_speed}км/ч)")
        print(f"вторая по скорости: {second_brand} ({second_speed} км/ч)")