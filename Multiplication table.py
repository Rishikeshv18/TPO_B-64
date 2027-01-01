#mulitplication table
'''a=int(input("ENTER A NUMBER FOR TABLE:"))
for i in range (1,11):
    print(a*i)'''

#Swapping of 2 numbers 
'''a=int(input("ENTER 1ST NUMBER:"))
b=int(input("ENTER 2ND NUMBER:"))
temp=a
a=b
b=temp 
print(a)
print(b)'''

#Greatest Number
'''no1=int(input("ENTER 1ST NUMBER:"))
no2=int(input("ENTER 2ND NUMBER:"))
no3=int(input("ENTER 3RD NUMBER:"))

if no1>no2 & no1>no3:
    print("Greater No. -", no1)
elif no2>no1 & no2>no3:
    print("Greater No. -", no2)
else:
    print("Greatest No. -", no3)'''

#TEMPRATURE - CELSIUS TO FARENHEIT
'''celsius=int(input("ENTER CELSIUS:"))
Farenheit=(celsius*1.8)+32
print("Farenheit:",Farenheit)'''

#Vowels counting
''''text=input("ENTER YOUR TEXT CUTIE:")
vowels="aeiouAEIOU"
count=0

for char in text:
    if char in vowels:
        count=count+1

print("TOTAL VOWELS:", count)'''

#Conversion of uppercase into lowercase
'''text = input("ENTER YOUR TEXT CUTIE: ")
vowels = "aeiou"

unique_vowels = set()

for char in text.lower():
    if char in vowels:
        unique_vowels.add(char)

print("Unique Vowels =", list(unique_vowels))
print("Count =", len(unique_vowels))'''

#Number in list only divisible by 5
'''num_list=[20,34,45,90,55,80,12]
div_list=[]
count=0
for i in num_list:
    if (i % 5==0):
        div_list.append(i)
        print(i)
    else:
        print("not found")
    count=count+1'''

#Only print unique numbers
'''num_list=[34,45,45,62,20,34]
unique_list=list(set(num_list))
print(unique_list)'''

#Find Leap year
'''y = int(input("ENTER THE YEAR YOU WANT TO CHECK:"))
if y % 4 == 0:
    
    if y % 100 == 0:
        if y % 400 == 0:
            
            print("Leap year") 
        else:
            print("Not a leap year")  
    else:
        print("Leap year") 
else:
    print("Not a leap year")'''

