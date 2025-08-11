students=("Roshan","Sakthi","Prasanna","Hari")
while True:
    user_input=int(input("Enter position:"))
    if user_input<0:
        print("Number cant be negative")
        continue 
    break
print(students[user_input-1])
