#creating an empty list
my_list= []
#Appending elements to the list
my_list.append(10)
my_list.append(20)
my_list.append(30)
my_list.append(40)
# Inserting an element at a specific position

my_list.insert(1, 15)
#Extending the list with multiple elements
my_list.extend ([50, 60,70])
# Removing the last element
my_list.pop()
#Sorting the list
my_list.sort()
#Finding and printing the index of value 30
index_30= my_list.index(30)
print("index of 30:", index_30)
