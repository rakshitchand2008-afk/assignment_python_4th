counter = int(input("Enter the initial counter value: "))

def modify_global():
    global counter
    counter += int(input("Enter an amount to add: "))

print("Before:", counter)
modify_global()
print("After:", counter)
