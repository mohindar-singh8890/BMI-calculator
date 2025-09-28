while True:
    print("1. Check BMI")
    print("2. EXIT")
    
    cond = int(input("Please enter your choice (1 or 2): "))
    
    if cond == 1:
        weight = float(input("Enter Weight in kg: "))
        height = int(input("Enter Height in cm: "))
        
        BMI = (weight * 10000) / (height * height)
        
        if BMI < 10 or BMI > 200:
            print(f"Your BMI is {BMI:.2f}, but it's nearly impossible biologically, so please check your input data.")
        elif BMI < 18.5:
            print(f"Your BMI is {BMI:.2f}, which is Underweight.")
        elif BMI <= 24.9:
            print(f"Your BMI is {BMI:.2f}, which is Normal weight.")
        elif BMI < 30:
            print(f"Your BMI is {BMI:.2f}, which is Overweight.")
        else:
            print(f"Your BMI is {BMI:.2f}, which is Obese.")
    
    elif cond == 2:
        print("DONE !!! THANK YOU FOR VISIT !!!")
        break
    else:
        print("Invalid input! Please enter 1 or 2.")
