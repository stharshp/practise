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

# to access something in a list we can use the indexing and slicing method.
# list[index]["dictionary key"] or list[index][index] or list[index][start:end]

# so now let's see another exmpel . 
# we will see three concepts here here . 
# sorted() , key = , lambda function and reverse = True
sorted(routers)
# so this return a new sorted list from the elements of any iterable.
# however dictionary are not directly sortable because they are not sequences, but we can sort the keys or values of a dictionary by using the sorted() function along with the key parameter and a lambda function.
# so for that we have to define the key on the basis of which we want to sort the dictionary. we can use a lambda function to define the key. and we can also use the reverse parameter to sort in descending order.
# third is lambda function which is a small anonymous function that can take any number of arguments, but can only have one expression. we can use a lambda function to define the key for sorting the dictionary.
#sorted_intfs = sorted(interfaces, key=lambda x: x["interfaces"])
# this means take an element called x from the list of interfaces and sort it on the basis of the value of the key "name" in the dictionary.
# so now we will see what is an enumerate function.
# so normally we write for looping like this . 
bgp_neighbors = [
    {"peer": "10.0.0.1" , "asn": 65001 , "state": "Established" , "uptime": "1d 2h 3m"  , "prefixes": 300},
    {"peer": "10.0.0.2" , "asn": 65002 , "state": "Established" , "uptime": "1d 2h 3m"  , "prefixes": 103},
    {"peer": "10.0.0.3" , "asn": 65003 , "state": "Established" , "uptime": "1d 2h 3m"  , "prefixes": 140},
    {"peer": "10.0.0.4" , "asn": 65004 , "state": "Established" , "uptime": "1d 2h 3m"  , "prefixes": 80}
]
for peer in bgp_neighbors:
    print(peer["peer"])

""" but what if we also want the numbering or we want to print the index of the peer along with the peer. so for that we can use the enumerate function. """
# enumerate provides two things index ( position number ) and the element itself . 

# example 
for idx, peer in enumerate(bgp_neighbors , start=1):
    print(idx , peer)


"""
so imagine the output like this . 
idx  peer
1    first bgp discovery 
2    second bgp discovery
3    third bgp discovery
so what the start does is that it starts from the index 1 as by default it starts from 0. so if we want to start from 1 we can use the start parameter.

so let's see another concept 
{peer['peer']:15s}
so it means peer['peer'] get the peer ip 15 allocates a width of 15 characters , then s means string. so it will print the peer ip in a width of 15 characters. if the peer ip is less than 15 characters it will add spaces to the right of the peer ip to make it 15 characters long. if the peer ip is more than 15 characters it will print the entire peer ip without any truncation.
"""
# so now we will see about the dictionary . 
router = {
    "hostname": "Router1",
    "management_ip": "10.0.0.1",
    "asn": 65001,
    "ospf_area": True,
    "ntp_server": "10.1.1.1"
}
# so unlike lists , dictionaries uses the keys to access their values . 
print(router["hostname"]) # output: "Router1"
print(router["management_ip"]) # output: "10.0.0.1"

# so now we see the dictionary method that we can use over the dictionary.
# d["key"] - direct access # to access a  key-value pair to the dictionary

# so what if the key does not exist then the python will give the key error . why because the python can't find the request key . 
# so now we will see the safe access method . 
password = router.get("password" , "password not defined . ")
print(password)

# so we can also use a key function to retrieve all the keys of the dictionary . 
# to retrieve all the keys we can use d.keys() to get all keys  
print(router.keys())
# in the similar way to get all the values we use the value() methods . 
print(router.values())
# we can also loop through the keys also . 
for key in router.keys():
    print(key)

# so we can also get the key value pair also . 
print(router.items())
# now we will see the update function . 
# so suppose we have default and router specific configs . 
defaults = {
    "username" : "admin",
    "ntp_server" : "10.0.0.1",
    "logging" :  "enabled"
}
r1_config = {
    "hostname" : "R1",
    "ntp_server" : "10.0.0.1"
}
# so this merges another dic-in place . 
defaults.update(r1_config)
print(defaults)

# so now we will see the pop functino . let's we have a dictionary and we want to remove and extract a key . 
ntp = router.pop("ntp_server")
print(ntp)
print(router)

# so now we will see the setdefault() functions ,so imagine we have a network inventory and some routers don't have an ntp configuration. 
# so it checks does the key exist . if yes return the key , if not then return the key with the default values .
# setdefault("key" , value) 
result = router.setdefault("ntp_server" , "10.0.0.1")
print(result)

# we can also use "key" in dictionary to check the membership test . so to check if something exist in the dictionary or not . 
bgp_neighbors = [
    {"peer": "10.0.0.1" , "asn": 65001 , "state": "Established" , "uptime": "1d 2h 3m"  , "prefixes": 300},
    {"peer": "10.0.0.2" , "asn": 65002 , "state": "Established" , "uptime": "1d 2h 3m"  , "prefixes": 103},
    {"peer": "10.0.0.3" , "asn": 65003 , "state": "Established" , "uptime": "1d 2h 3m"  , "prefixes": 140},
    {"peer": "10.0.0.4" , "asn": 65004 , "state": "Established" , "uptime": "1d 2h 3m"  , "prefixes": 80}
]
for p in bgp_neighbors:
    if p["peer"] == "10.0.0.1":
        print("bgp peer existed ")