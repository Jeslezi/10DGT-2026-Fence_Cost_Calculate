def num_checker(question):
    
    #Error statement
    error = "Please enter a number that is more than zero\n"
    while True:
        
        try:
            #Ask the user for the width
            response = float(input(question))
            
            #Checks if the width is more than zero
            if response > 0:
                return response
            else:
                #If it isn't print the error code   
                print(error)
        except ValueError:
            print(error)


#Main Routine
keep_going = ""
while keep_going == "":
    
    #Ask for the width and height of the Shape
    width = num_checker("Width: ")
    height = num_checker("height: ")
    cost = num_checker("cost/m: ")
    
    #Calculate the perimeter
    perimeter = 2 * (width + height)
    cost_of_fencing = perimeter * cost
    
    #Display output
    print(f"Perimeter: {perimeter} meters")
    print(f"Cost of Fencing:{cost_of_fencing}")

#Ask user if they want to keep going
    keep_going = input("Press enter to keep going or any key to quit. ")
    print()

print("Thank you for using the fencing cost calculator")