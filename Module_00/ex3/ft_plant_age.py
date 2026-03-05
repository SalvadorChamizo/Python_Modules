def ft_plant_age():

    days = input("Enter plat age in days: ")

    if int(days) > 60:
        print("Plant is ready to harvest!")
    else:
        print("Plant needs more time to grow.")
