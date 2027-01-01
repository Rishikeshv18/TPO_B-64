#left triangle pattern 
'''for row in range(1,6):
    for num in range(row):
        print(num,end=" ")
    print("\n")'''

#Reverse the given number using for loop
'''n=int(input("enter a number:"))
rev = ''
for ch in str(n):
    rev = ch + rev
print(int(rev))'''

#Reverse the given number using while loop
'''n = int(input("enter a number:"))
rev = 0

while n > 0:
    d = n % 10
    rev = rev * 10 + d
    n //= 10
print(rev)'''

#Reverse the given number using string slicing 
'''n = int(input("enter a number:"))
rev = int(str(n)[::-1])
print(rev)'''

#Palindrome Number 
'''numb=int(input("ENTER YOUR NUMBER:"))
num_str = str(numb)
if num_str == num_str[::-1]:
    print("Number is palindrome.")
else:
    print("Number is not a palindrome.")'''

#Sum of first n natural numbers 
'''n = int(input("ENTER A POSITIVE INTEGER: "))
total = 0
for i in range(1, n + 1):
    total += i
print("SUM OF FIRST:", n, "NATURAL NUMBERS IS:", total)'''

#Find the largest from the list 
'''a = [10, 24, 76, 23, 12,43,55,2,77,44,25,74,]
largest = max(a)
print(largest)'''  
#alternate way 
'''a = [10, 24, 76, 23, 12, 43, 55, 2, 77, 44, 25, 74]
largest = a[0]
for i in a:
    if i > largest:
        largest = i
print("DIGGAJ IN THE GAME =",largest)'''

#Minimum Number in the list
'''a = [10, 24, 76, 23, 12, 43, 55, 2, 77, 44, 25, 74]
Minimum = a[0]
for i in a:
    if i < Minimum:
        Minimum = i
print("ILLEST IN THE GAME =",Minimum)'''

#Count even and odd numbers from the list 
'''numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9,10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20]
even_count = 0
odd_count = 0
for num in numbers:
    if num % 2 == 0:
        even_count= even_count+1
    else:
        odd_count =odd_count+1
print("Even numbers:", even_count)
print("Odd numbers:",odd_count)'''
