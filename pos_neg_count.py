positive=0
negative=0
zero=0
print("Press -1 to exit")
while True:
    num=int(input("Enter a number:"))
    if num==-1:
        break
    elif num>0:
        positive+=1
    elif num==0:
        zero+=1
    else:
        negative+=1
print("Positive:",positive)
print("negative:",negative)
print("Zeros:",zero)