my_tasks=[]
while True:
     print(" Welcome to the to do list app")
     print(" 1. View list\n 2. Add a task\n 3. Remove a task\n 4. Exit")
     choice=int(input("Which option do you choose?"))

     if choice==1:
         if len(my_tasks)==0:
             print("Your list is empty")
         else:    
             for i in my_tasks:
                 print(i)
     if choice==2:
         add=input("what would you like to add?")
         my_tasks.append(add)
         print("Your item has been added.")
    
     if choice==3:
         remove_1=input("What would you like to remove?")
         if remove_1 in my_tasks:
             my_tasks.remove(remove_1)
             print("This item has been removed.")
        
         else:
             print("This item does not exist")

     if choice==4:
        print("Goodbye")
        break

