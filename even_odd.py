#python program to check if a number is even or odd

#taking input from user
number=int(input("Enter a number: "))

#checking even or odd condition using if-else and printing result
if number%2==0:
    print(f"{number} is an even number.")
else:
    print(f"{number} is an odd number.")