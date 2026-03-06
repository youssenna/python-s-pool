"""
Docstring for ex1.ft_plot_area.

A community garden needs to know the area of a rectangular plot. this function
named ft_plot_area will asks for length and width, then calculates
and displays the
area.

"""


def ft_plot_area():
    len = int(input("Enter length: "))
    wid = int(input("Enter width: "))
    print("Plot area: ", len * wid)
