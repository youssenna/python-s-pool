
"""
Docstring for ex2.ft_harvest_total.

A gardener harvested vegetables on 3 different days.
this function named ft_harvest_total
will asks for the weight of each harvest and calculates the total.
"""


def ft_harvest_total():
    day1 = int(input("Day 1 harvest: "))
    day2 = int(input("Day 2 harvest: "))
    day3 = int(input("Day 3 harvest: "))
    total = day1 + day2 + day3
    print(f"Total harvest: {total}")
