decimal=int(input("Enter a decimal number:"))
i=0
binary_num=0
while(decimal!=0):
    remainder=decimal%2
    binary_num=binary_num+remainder*(10**i)
    decimal=decimal//2
    i=i+1
print(binary_num)