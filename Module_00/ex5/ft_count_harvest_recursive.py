def ft_count_harvest_recursive(days: int | None = None, day: int = 1):

    if days is None:
        days = int(input("Days until harvest: "))

    if day > days:
        return

    print("Day", day)

    if day == days:
        print("Harvest time!")
        return

    ft_count_harvest_recursive(days, day + 1)
