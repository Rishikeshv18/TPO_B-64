#AFTER BREAK (28/11/2026,SATURDAY)

'''print("======AREA OF CIRCLE======")
#Area of circle using arguements
def area_of_circle(radius,pi=3.14): #pi is default arguement 
    return pi * radius * radius
r = int(input("ENTER THE RADIUS OF CIRCLE ="))
print("AREA OF CIRCLE =", area_of_circle(r))'''

#Calculate Simple Interest 
'''def rate_of_interest(si, p, t):
    return (si * 100) / (p * t)

si = int(input("ENTER THE SIMPLE INTEREST ="))  
p = int(input("ENTER THE PRINCIPLE AMOUNT ="))  
t = int(input("ENTER THE TIME ="))       
r = rate_of_interest(si, p, t)
print("Rate of interest =", r, "%")'''

#c to f temp conversion
'''celsius=int(input("enter celsius:"))
def celsius(celsius,f):
    return celsius*9/5 
f=int(input("ENTER THE CELSIUS ="))
print("FARENHEIT=",faren(f))'''

#Create dictionary of countries and capitals 
'''countries = {
    "India": "Delhi",
    "USA": "Washington DC",
    "Japan": "Tokyo",
    "China": "Beijing",
    "Nepal": "Kathmandu",
}

def getCapital(countries, country):
    capital = countries.get(country)
    if capital:
        print("CAPITAL =", capital)
    else:
        print("Capital not found for:", country)

# Call the function
getCapital(countries, "Japan")
getCapital(countries, "China")
getCapital(countries, "Nepal")
getCapital(countries, "France")'''

# student dictionary
students = {
    "shravani": 8,
    "Sakshi": 8.54,
    "Akansha": 8.25,
    "Tanisha": 7.8,
    "Rishikesh": 8,
}
name = input("ENTER STUDENT NAME: ")

if name in students:
    print(name,"'s pointer= ", students[name])
else:
    print("Student not found")