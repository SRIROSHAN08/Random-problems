decimal=float(input("Enter a number:"))
octal_number=0
i=0
while(decimal!=0):
    remainder=decimal%8
    octal_number=octal_number+remainder*(10**i)
    decimal=decimal/8
    i=i+1
print(int(octal_number))