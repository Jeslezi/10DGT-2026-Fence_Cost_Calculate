def num_checker(question):
    
    #Error statement
    error = "Please enter a valid number or a number that is more than zero\n"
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

def shape_checker(question):
    
    #Error statement
    error = "Please enter a four sided shape, triangle, or circle\n"
    while True:
        
        try:
            #Ask the user for the width
            response = str(input(question))
            
            #Checks if the shape is valid
            if response == "square" :
                return response
            elif response == "circle" :
                return response
            elif response == "rectangle" :
                return response
            elif response == "triangle" :
                return response
            elif response == "rhombus" :
                return response
            elif response == "parallelogram" :
                return response
            elif response == "kite" :
                return response
            elif response == "trapezium" :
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
    shape = shape_checker("Shape: ")
    
    #Define the PI
    PI = 3.14159
    #Calculate perimeter of square
    if shape == "square":
        cost = num_checker("Cost/M: ")
        width = num_checker("Width: ")
        height = num_checker("Height: ")
        perimeter = 2 * (width + height)
        cost_of_fence = perimeter * cost
    #Calculate perimeter of circle 
    if shape == "circle":
        cost = num_checker("Cost/M: ")
        diameter = num_checker("Diameter: ")
        perimeter = PI * diameter
        cost_of_fence = perimeter * cost
    #Calculate perimeter of rectangle
    if shape == "rectangle":
        cost = num_checker("Cost/M: ")
        width = num_checker("Width: ")
        height = num_checker("Height: ")
        perimeter = 2 * (width + height)
        cost_of_fence = perimeter * cost
    #Calculate the perimeter of a triangle
    if shape == "triangle":
        cost = num_checker("Cost/M: ")
        length = num_checker("length of one side: ")
        perimeter = 3 * length
        cost_of_fence = perimeter * cost
    if shape == "rhombus":
        cost = num_checker("Cost/M: ")
        length = num_checker("length of one side: ")
        perimeter = 4 * length
        cost_of_fence = perimeter * cost
    if shape == "parallelogram":
        cost = num_checker("Cost/M: ")
        width = num_checker("Width: ")
        height = num_checker("Height: ")
        perimeter = 2 * (width + height)
        cost_of_fence = perimeter * cost
    if shape == "kite":
        cost = num_checker("Cost/M: ")
        width = num_checker("Side A: ")
        height = num_checker("Side B: ")
        perimeter = 2 * (width + height)
        cost_of_fence = perimeter * cost
    if shape == "trapezium":
        cost = num_checker("Cost/M: ")
        sideA = num_checker("Side A: ")
        sideB = num_checker("Side B: ")
        sideC = num_checker("Side C: ")
        sideD = num_checker("Side D: ")
        perimeter = sideA + sideB + sideC + sideD
        cost_of_fence = perimeter * cost
#Output results
    print(f"\nPerimeter: {perimeter}m ")
    print(f"Cost of fence: {cost_of_fence}$")


#Ask user if they want to keep going
    keep_going = input("\nPress enter to keep going or any key to quit. ")
    print()

print("Thank you for using the fencing cost calculator")
