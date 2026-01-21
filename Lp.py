num = int(input("Enter a number: "))
reverse = 0

while num > 0:
    digit = num % 10
    reverse = reverse * 10 + digit
    num //= 10

print("Reversed number:", reverse)


num = int(input("Enter a number: "))
count = 0

while num > 0:
    count += 1
    num //= 10

print("Digits:", count)

for i in range(1, 5):
    for j in range(1, i + 1):
        print(j, end=" ")
    print()

for i in range(1, 5):
    print("* " * i)

num = int(input("Enter a number: "))

for i in range(1, 11):
    print(num, "x", i, "=", num * i)

total = 0
for i in range(1, 11):
    total += i

print("Sum =", total)

for i in range(1, 31):
    if i % 3 == 0:
        print(i)

for i in range(1, 21):
    if i % 2 != 0:
        print(i)

for i in range(1, 21):
    if i % 2 == 0:
        print(i)

for i in range(5):
    print("Hello World")
