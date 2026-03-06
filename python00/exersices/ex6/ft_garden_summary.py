"""
Docstring for ex6.ft_garden_summary

This function ft_garden_summary asks for a garden name and the number
of plants, then displays a simple summary with a fixed status message

"""


def ft_garden_summary():
    name = input("Enter garden name: ")
    Plants = input("Enter number of plants: ")
    print(f"Garden: {name}")
    print(f"Plants: {Plants}")
    print("Status: Growing well!")
