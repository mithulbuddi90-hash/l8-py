
number = int(input("Enter a integer: "))
if number < 0:
    number = -number

if number == 0:
    count = 1
else:
    count = 0
    while number > 0:
        number = number // 10
        count += 1

print("Total digits:", count)
