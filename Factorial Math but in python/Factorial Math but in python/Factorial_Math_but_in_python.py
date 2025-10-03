#Andrew Stein
#4/19/2022
#The idea of this program is to allow the user to enter a number and then the program will give you the factorial of that number in python

bolloopcondition = True
while bolloopcondition == True:
    try:
        IntUserInput = int(input("Please enter a numeric value greater than 0: "))
        intfactorial = 0
        intfinalproduct = 1
        for loopcounter in range(IntUserInput):
            intfactorial = intfactorial + 1
            intfinalproduct = intfinalproduct * intfactorial
        print(intfactorial , "! is equal to" , intfinalproduct)
        bolloopcondition = False
    except:
        print("Error, please enter valid data, if issues continue please contact support")
        bolloopcondition = True

#Input: 4
#Output: 24
#
#Input: 3
#Output: 6