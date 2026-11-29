num = 1
sum = 0

while(num <= 10):
    print("Current Sum : ", sum , " + ", num , " = ", sum +num)
    sum = sum + num
    num = num + 1
    print("Next Number : ", num)

print("Sum of First 10 Natural Numbers :", sum)