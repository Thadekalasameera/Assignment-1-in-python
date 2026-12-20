num = int(input("Enter a number: "))
temp = num
digits = len(str(num))
sum = 0
while num > 0:
    rem = num % 10
    sum = sum + rem ** digits
    num = num // 10

if temp == sum:
    print("It is an Armstrong number")
else:
    print("It is not an Armstrong number")
