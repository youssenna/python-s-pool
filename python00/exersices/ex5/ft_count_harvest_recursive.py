"""
Docstring for ex5.ft_count_harvest_recursive
the description you will find it on the top of
other file on the same root
diroctory of this file.
"""


def recursion_print_day(day):
    if day <= 0:
        return
    else:
        recursion_print_day(day - 1)
        print(f"Day {day}")


def ft_count_harvest_recursive():
    day = int(input("Days until harvest: "))
    recursion_print_day(day)
    print("Harvest time!")
