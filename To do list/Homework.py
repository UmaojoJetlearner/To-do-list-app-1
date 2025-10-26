order=[]
while True:
     print(" Welcome to the pizza app")
     print(" 1. View pizza order\n 2. Add a pizza\n 3. Remove a pizza\n 4. finish order")
     choice=int(input("Which options do you choose? Please pick 3 pizzas."))

     if choice==1:
         if len(order)==0:
             print("You have no orders yet.")
         else:    
             for i in order:
                 print(i)
     if choice==2:
         pizza=input("what pizza would you like to add?")
         order.append(pizza)
         print("Your pizza has been added.")
    
     if choice==3:
         remove_1=input("What pizza would you like to remove?")
         if remove_1 in order:
             order.remove(remove_1)
             print("This item has been removed.")
        
         else:
             print("This pizza was not added.")

     if choice==4:
         print(order)
         print("Thank you for ordering")
         break