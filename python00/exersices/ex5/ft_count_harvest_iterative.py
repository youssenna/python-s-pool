"""
Docstring for ex5.ft_count_harvest_iterative

This file has functions named ft_count_harvest_iterative and
ft_count_harvest_recursive.Both functions should count from
1 to a given number, printing each day until harvest
time.
++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
| other function you will find it on ther file on the root |
|         directory of this file                           |
++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
"""


def ft_count_harvest_iterative():
    harvest_day = int(input("Days until harvest: "))
    for x in range(1, harvest_day + 1):
        print(f"Day {x}")
    print("Harvest time!")
