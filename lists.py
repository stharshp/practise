# now we will see how to manage the collection of netowrk objects. 
# first we will see the list data structure.
"""
so a list is a collection of items that are ordered and changeable. like we can add , remove or modify elements in a list . 
allow dupqlicate elements and can contain different data types.
we can create a list by placing all the items (elements) inside square brackets [] , separated
"""
# so suppose we have these 5 routers
routers = ["Router1", "Router2", "Router3", "Router4", "Router5"]
# so our list will have the indexing like this 
# # 0         1         2         3         4
print(routers[0])  # Output: "Router1"
# now we will see how to add an element to the list.
routers = ["Router1", "Router2", "Router3", "Router4", "Router5"]
routers.append("Router6")
print(routers)  # Output: ["Router1", "Router2", "Router3", "Router4", "Router5", "Router6"]
# REMEMBER THAT THE APPEND ADDS AT THE END OF THE LIST.
# now we will see the extend method which is used to add multiple elements to the list at once.
routers = ["Router1", "Router2", "Router3", "Router4", "Router5"]
routers.extend(["Router6", "Router7"])
print(routers)  # Output: ["Router1", "Router2", "Router3", "Router4", "Router5", "Router6", "Router7"]

# now we will see the difference between append and extend method.
routers = ["Router1", "Router2", "Router3", "Router4", "Router5"]
routers.append(["Router6", "Router7"])
print(routers)  # Output: ["Router1", "Router2", "Router3", "Router4", "Router5", ["Router6", "Router7"]]
# so as you can see the append method adds the entire list as a single element to the

# now we will see the insert method which is used to add an element at a specific position in the list.
routers = ["Router1", "Router2", "Router3", "Router4", "Router5"]
routers.insert(2, "Router6")
print(routers)  # Output: ["Router1", "Router2", "Router6", "Router3", "Router4", "Router5"]    

# now we will see the remove method which is used to remove a specific element from the list.
routers = ["Router1", "Router2", "Router3", "Router4", "Router5"]
routers.remove("Router3")
print(routers)  # Output: ["Router1", "Router2", "Router4", "Router5"]

# now we will see the pop method which is used to remove an element from a specific position in the list.
routers = ["Router1", "Router2", "Router3", "Router4", "Router5"]
routers.pop(2)
print(routers)  # Output: ["Router1", "Router2", "Router4", "Router5"]
# so the pop method removes the element at the specified index and returns it. if no index is specified, it removes and returns the last element in the list.

# important difference between remove(x) , pop(i) and pop()

# now we will see the sort method which is used to sort the elements of the list in ascending order.
routers = ["Router3", "Router1", "Router5", "Router2", "Router4"]
routers.sort()
print(routers)  # Output: ["Router1", "Router2", "Router3", "Router4", "Router5"]

# we can also sort the list in descending order by passing the reverse=True argument to the sort method.
routers = ["Router3", "Router1", "Router5", "Router2", "Router4"]
routers.sort(reverse=True)
print(routers)  # Output: ["Router5", "Router4", "Router3", "Router2", "Router1"]

# now we will see the sorted() function which is used to return a new sorted list from the elements of any iterable.
routers = ["Router3", "Router1", "Router5", "Router2", "Router4"]
sorted_routers = sorted(routers)
print(sorted_routers)  # Output: ["Router1", "Router2", "Router3", "Router4", "Router5"]
# so the sorted function does not modify the original list, it returns a new sorted list.

# so the difference between the sort and the sorted function is that the sort method modifies the original list, while the sorted function returns a new sorted list without modifying the original list.

# now we will see functions for the finding and counting elements in a list.
# we can use the index() method to find the index of a specific element in the list
routers = ["Router1", "Router2", "Router3", "Router4", "Router5"]
index = routers.index("Router3")
print(index)  # Output: 2

# network example of interfaces 
interfaces = ["GigabitEthernet0/0", "GigabitEthernet0/1", "GigabitEthernet0/2", "GigabitEthernet0/3"]
# we can use the index() method to find the index of a specific interface in the list   
index = interfaces.index("GigabitEthernet0/2")
print(index)  # Output: 2

# now we will see the count() method which is used to count the number of occurrences of a specific element in the list.
routes = ["OSPF", "EIGRP", "BGP", "OSPF", "RIP", "OSPF"]
count = routes.count("OSPF")
print(count)  # Output: 3   

# now we will reversing and coping a list.
# we can use the reverse() method to reverse the order of the elements in the list.
routers = ["Router1", "Router2", "Router3", "Router4", "Router5"]
routers.reverse()
print(routers)  # Output: ["Router5", "Router4", "Router3", "Router2", "Router1"]

# copy functions . 
# we can use the copy() method to create a shallow copy of the list.
routers = ["Router1", "Router2", "Router3", "Router4", "Router5"]
copied_routers = routers.copy()
print(copied_routers)  # Output: ["Router1", "Router2", "Router3", "Router4", "Router5"]

# clear does clear the elemenets of the list  
routers.clear()
print(routers)  # Output: []