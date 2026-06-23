# Ask the user for their response and loop until they
# enter a number that is more than zero
def num_check(question):

    error = "Please enter a number greater than zero\n"
    while True:

        try:
            # ask the user for a number
            response = float(input(question))
            # check that the number is more than zero
            if response > 0:
                return response
            else:
                print(error)

        except ValueError:
            print(error)


keep_going = ""

while keep_going == "":

    # Get width and height
    width = num_check("Width: ")
    height = num_check("Height: ")

    # calculate the area / perimeter
    area = width * height
    perimeter = 2 * (width + height)

    # Display output
    print()
    print(f"Perimeter: {perimeter} units")
    print(f"area: {area} square units")

    # Ask user if they want to keep going
    keep_going = input("Press enter to continue or press any key to quit. ")
    print()

print("Thank you for using the area / perimeter calculator")
