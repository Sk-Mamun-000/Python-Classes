num1 = int(input("enter first number: "))
num2 = int(input("enter second number: "))
num3 = int(input("enter third number: "))

if (num1 > num2 and num1 > num3):
    print(num1, "first number is the greatest number")
elif (num2 > num1 and num2 > num3):
    print (num2, "second number is the greatest number")
else:
    print (num3, "third number is the greatest number")        