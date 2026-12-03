name = input("Enter the global name: ")

def same_name_demo():
    name = input("Enter the local name: ")
    print("Inside function:", name)

print("Outside function:", name)
same_name_demo()
