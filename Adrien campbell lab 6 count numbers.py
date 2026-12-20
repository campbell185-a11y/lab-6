#Adrien Campbell Python. Count numbers using a while loop based on user start, end, and step values

#write a function that gets start, end, and step values and prints the numbers with a while loop
def countNumbers():
    #this is how the user inputs the start, end, and step values
    startVal = int(input("Enter a start value: "))
    endVal = int(input("Enter an end value: "))
    stepVal = int(input("Enter a step value: "))

    #checks that the step is not 0 so it does not cause an error
    if stepVal == 0:
        print("Error: step value cannot be 0.")
        return

    #starts at the beginning value for the loop
    currentVal = startVal

    #counts up if the step is positive, or counts down if the step is negative
    if stepVal > 0:
        while currentVal <= endVal:
            print(currentVal)
            currentVal = currentVal + stepVal
    else:
        while currentVal >= endVal:
            print(currentVal)
            currentVal = currentVal + stepVal

#main function that runs the program and asks if the user wants to run again
def main():
    #starts at yes so the while loop runs at least once
    again = "y"
    while again.lower() == "y" or again.lower() == "yes":
        countNumbers()
        #asks the user if they want to run the program again
        again = input("Do you want to run again? (y/n): ")

#executes the command
main()