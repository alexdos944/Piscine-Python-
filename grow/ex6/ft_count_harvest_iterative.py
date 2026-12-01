def ft_count_harvest_iterative() -> None:
    day = int(input("Days until harvest: "))
    i = range(1, day + 1)
    for n in i:
        print("day ", n)
    print("Harvest time!")
