print("..........Company Employee Work List............")

employees = {
    "aditya":["Analyse company data"],
    "abhishek":["Check staff problem"],
    "rohan":["Create a team for new project"],
    "rahul":["Check security of company data"],
    "sohan":["Lead all managers"]
}

employees_names = input("Enter your Name:").strip().lower()
if (employees_names in employees):
    print("yes! you are selected in company\nyour name in list:", employees_names)
    
    while True:
        print("\nHere are Options....\n")
        print("1.check your task")
        print("2.add your task")
        print("3.remove your task")
        print("4.exit")
        
        choice = int(input("Enter your choice: "))
        if choice == 1:
            print("your task: ", employees[employees_names])
        elif choice == 2:
            task = input("Enter your new task to Add in list:")
            employees[employees_names].append(task)
        elif choice == 3:
            task = input("Enter your task to remove from the list:")
            if (task in employees[employees_names]):
                employees[employees_names].remove(task)
                print("Task removed from the list:", employees[employees_names])
                
            else:
                print("This task not found in your list:", task)
            
        elif choice == 4:
            print("Thank you!")
            break
        else :
            print("Enter valid Choice!")
            
else:
    print("Your name is not in the list.\n", employees.keys())