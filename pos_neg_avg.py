positive=0
p_sum=0
negative=0
n_sum=0
zeros=0
while True:
    num=int(input("Enter a number:"))
    if num==-1:
        break
    elif num>0:
        positive+=1
        p_sum+=num
    elif num==0:
        zeros+=1
    else:
        negative+=1
        n_sum+=num
print("Positive count:",positive)
print("Negative count:",negative)
print("Avg of Positive",p_sum/positive)
print("Avg of Negative",n_sum/negative)
print(zeros)