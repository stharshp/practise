interface = "  GigabitEthernet0/0  "
cleaned_interface = interface.strip()
print("output for the strip method:", cleaned_interface)  # Output: "GigabitEthernet0/0"
# to remove the spaces from the both sides . 

config = "ip address 192.168.1.1 255.255.255.0"
result = config.split()
print("output for the split method:", result)  # Output: ['ip', 'address', '192.168.1.1', '255.255.255.0']

# then we can also access the individual elements of the list using indexing
print("First element:", result[0])  # Output: "ip"
print("Second element:", result[1])  # Output: "address"

# now we will see the splitlines method 
output = """ GigabitEthernet0/0 is up, line protocol is up
  Hardware is iGbE, address is 5254.00ff.1a2b (bia 5254.00ff.1a2b)
  Internet address is 192.168.1.1/24"""
interfaces = output.splitlines()
print("output for the splitlines method:", interfaces)
# split line will split the string into a list of lines based on the newline character.

# then we can also process each line individually using a loop
for line in interfaces:
    print("Line:", line)    

# 4 now we will see the startswith method
interface_status = "GigabitEthernet0/0 is up, line protocol is up"
print("Does the string start with 'GigabitEthernet'? ", interface_status.startswith("GigabitEthernet"))  # Output: True             
# output will be boolean value True or False based on the condition.

# 5 now we will see the endswith method
interface_status = "GigabitEthernet0/0 is up, line protocol is up"  
print("Does the string end with 'up'? ", interface_status.endswith("down"))  # Output: False
# so this will print false because the string does not end with 'down' it ends with 'up'.

# 6 now we will see the find method
interface_status = "GigabitEthernet0/0 is up, line protocol is up"  
print("Index of 'line':", interface_status.find("line"))  # Output: 21
# so this will print the index of the first occurrence of the substring 'line' in the
# if the text does not contain the substring, it will return -1.
print("Index of 'down':", interface_status.find("down"))  # Output: -1
#7 now we will see the replace method
interface_status = "GigabitEthernet0/0 is up, line protocol is up"
new_interface_status = interface_status.replace("up", "down")
print("output for the replace method:", new_interface_status)  # Output: "GigabitEthernet0/0 is down, line protocol is down"
# this helps if we want to covert the abbreviated cisco interface name  
# another example 
config = "ip address 192.168.1.1 255.255.255.0"
print(config.replace("192.168.1.1", "10.0.0.1"))  # Output: "ip address 10.0.0.1 255.255.255.0"

# 7 and 8 now we will see the upper and lower method
interface_status = "GigabitEthernet0/0 is up, line protocol is up"
print("output for the upper method:", interface_status.upper())  # Output: "GIGABITETHERNET0/0 IS UP, LINE PROTOCOL IS UP"
print("output for the lower method:", interface_status.lower())  # Output: "gigabitethernet0/0 is up, line protocol is up"

# another example will be 
device = "cIsCo"
print("output for the upper method:", device.upper())  # Output: "CISCO"
print("output for the lower method:", device.lower())  # Output: "cisco"
# or 
if device.lower() == "cisco":
    print("The device is a Cisco device.")  # Output: "The device is a Cisco device."


# this help to normalize the case of strings for comparison or processing purposes.
# imp 9 join method
vlans = [ "100", "200", "300"]
result = ",".join(vlans)
print("output for the join method:", result)  # Output: "100,200,300"
# this will join the elements of the list into a single string, with each element separated by
# so we can also use a different separator, such as a space or a hyphen, by changing the string used to call the join method.
result_with_space = " ".join(vlans)
print("output for the join method with space:", result_with_space)  # Output: "100 200 300"
result_with_hyphen = "-".join(vlans)
print("output for the join method with hyphen:", result_with_hyphen)  # Output: "100-200-300"
# isdigit() method
vlan_id = "100"
print(vlan_id.isdigit())  # Output: True
# so this help to check if the string contains only digits, which can be useful for validating user input or processing data.
vlan = "VLAN100"
print(vlan.isdigit())  # Output: False

# we can also use with an if statement . 
vlan_id = "200"
if vlan_id.isdigit():
    print(f"{vlan_id} is a valid VLAN ID.")  # Output: "200 is a valid VLAN ID."        
else:
    print(f"{vlan_id} is not a valid VLAN ID.")

# so this help to validate the numeric input before creating vlan configurations. 
# cout () so this help to count the number of occurrences of a substring within a string.
config = """interface GigabitEthernet0/0
interface GigabitEthernet0/1
interface GigabitEthernet0/2
interface GigabitEthernet0/0
router ospf 1 
"""
result = config.count("interface")
print(result)  # Output: 4
# another example will be
config = "!!!interface GigabitEthernet0/0!!!"
result = config.count("!")
print(result)  # Output: 6

# lstrip() method this help to remove leading whitespace characters from the string.
interface = "   GigabitEthernet0/0   "
cleaned_interface = interface.lstrip()
print("output for the lstrip method:", cleaned_interface)  # Output: "GigabitEthernet0/0   "

cisco.r1()
# this is a just test commit for the github repo.
cisco.r2()