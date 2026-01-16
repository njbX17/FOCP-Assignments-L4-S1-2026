def average(values):
    """ Calculates the average of the given list. """
    total = 0
    for n in values:  # total the given values
        total += float(n)
    return total / len(values)  # return calculated average

# check if running as script or being imported
if __name__ == "__main__":
    import sys
    # if command line arguments provided, calculate their average
    if len(sys.argv) > 1:
        # convert arguments to list (skip program name)
        args = sys.argv[1:]
        result = average(args)
        print("Average of command line arguments is", result)
    else:
        print("No arguments provided")
else:
    # initialisation statement when imported as module
    print("Welcome, utils module has been imported and initialised!")
