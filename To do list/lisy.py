my_list=["Vanilla","eggs","milk chocolate","Football"]
print (my_list)
print(my_list[2])
# length of a list
print(len(my_list))

#looping through a list
for i in my_list:
  print(i) 
  
  
#adding items
my_list.append("French Fries")
print(my_list)

print(my_list[3])

#remove items
# my_list.remove("eggs")
# print(my_list)

my_list.pop(0)
print(my_list)

#edit an item in list
my_list[3]="ball"
print(my_list)

#check if an item is in the list
if "eggs" in my_list:
  print("we have eggs in the list")
  
if "french fries" not in my_list:
  print("item not found")
  
#reverse a list
my_list.reverse()
print(my_list)

numbers=[10,51,20,5]
#sort a list
numbers.sort()
print(numbers)

#slice a list
print(numbers[2:])


  