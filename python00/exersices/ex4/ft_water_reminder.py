"""
Docstring for ex4.ft_water_reminder

This function ft_water_reminder asks for the number of days since last
watering. If it’s more than 2 days, print "Water the plants!", otherwise
print "Plants arefine".
"""


def ft_water_reminder():
    last_watering = (int(input("Days since last watering: ")))
    if last_watering > 2:
        print("Water the plants!")
    else:
        print("Plants are fine")
