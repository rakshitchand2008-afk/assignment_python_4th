def default_demo(name="Guest"):
    print("Hello,", name)

name = input("Enter name (press Enter for Guest): ")
if name:
    default_demo(name)
else:
    default_demo()
