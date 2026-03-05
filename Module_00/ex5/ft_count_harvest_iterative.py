def ft_count_harvest_iterative():

    days = input("Days until harvest: ")
    days_num = int(days)

    for day in range(days_num):
        print("Day", day + 1)
        if day + 1 == days_num:
            print("Harvest time!")
