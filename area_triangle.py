#!/usr/bin/env python3
# Created By: Bryson Grant
# Date: 12/07/26
# This program calculates the area of a triangle


def calc_area(height, base):
    # Calculate area
    area = (base * height) / 2
    # Display area
    print("The area of the triangle is {} cm²".format(area))


def main():
    # Get inputs
    height = input("Enter the height of the triangle (cm) ")
    base = input("Enter the base of the triangle (cm) ")

    try:
        # Check to see if they are invalid
        height_flo = float(height)
        base_flo = float(base)
        # Check if they are positive
        if height_flo < 0 or base_flo < 0:
            print("Please enter a valid positive number")
        else:
            calc_area(height_flo, base_flo)

    except:
        print("Please enter a valid number")


if __name__ == "__main__":
    main()
