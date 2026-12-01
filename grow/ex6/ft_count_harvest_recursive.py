def recu(n, day):
    if n > day:
        return
    print("day", n)
    n += 1
    return recu(n, day)


def ft_count_harvest_recursive() -> None:
    day = int(input("Days until harvest: "))
    n = 1
    recu(n, day)
    print("Harvest time!")
