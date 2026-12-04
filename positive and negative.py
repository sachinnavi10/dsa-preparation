numbers = [10, -5, 20, -8, 0, 15, -3]

positiveNumber = 0
negativeNumber = 0
zero = 0

for num in numbers:
    if num > 0:
        positiveNumber += 1
    elif num < 0:
        negativeNumber += 1
    else:
        zero += 1

print("Positive number:", positiveNumber )
print("Negative number:", negativeNumber)
print("Zero:", zero)