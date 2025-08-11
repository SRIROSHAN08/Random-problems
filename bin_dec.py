binary=int(input("Enter a binary number:"))
i=0
decimal_num=0
while (binary!=0):
    remainder=binary%10
    decimal_num=decimal_num+remainder*(2**i)
    binary=binary//10
    i=i+1
print(decimal_num)