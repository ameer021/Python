choice = "y"

while choice == "y":

    # This section gets the quiz marks from the user
    quiz_1 = int( input("Enter Quiz 1 mark: ") )
    quiz_2 = int( input("Enter Quiz 2 mark: ") )
    quiz_3 = int( input("Enter Quiz 3 mark: ") )

    average = (quiz_1 + quiz_2 + quiz_3) / 3

    if average >= 50:
        print("Pass")
    else:
        print("Fail")

    choice = input("Continue? Select Y/N: ")

print("Program Ended")