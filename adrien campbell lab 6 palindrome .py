#Adrien Campbell Python. Check if a user-entered string is a palindrome using a while loop

#write a function that takes a string and returns True if it is a palindrome, or False otherwise
def isPalindrome(text):
    #cleans up spaces and makes it lowercase so words and phrases check cleanly
    cleaned = text.replace(" ", "").lower()

    #sets pointers at the start and end of the string
    left = 0
    right = len(cleaned) - 1

    #compares matching characters from both ends while moving inward
    while left < right:
        if cleaned[left] != cleaned[right]:
            return False
        left = left + 1
        right = right - 1

    return True

#main function that asks for input, displays whether it is a palindrome, and allows repeating
def main():
    #starts at yes so the program runs at least once
    again = "y"
    while again.lower() == "y" or again.lower() == "yes":
        #this is how the user inputs the string
        userWord = input("Enter a string: ")

        #checks if the string is a palindrome and outputs the result
        if isPalindrome(userWord):
            print("True -", userWord, "is a palindrome.")
        else:
            print("False -", userWord, "is not a palindrome.")

        #asks the user if they want to run again
        again = input("Do you want to run again? (y/n): ")

#executes the command
main()