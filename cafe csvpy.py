import csv
with open("C:\\Users\\RISHIKESH'S PC\\TPO NOV DEC\\TPO lect 6\\cafe_menu.csv", newline='') as csvfile:
    data = csv.reader(csvfile, delimiter=' ')
    for row in data:
        print(" ".join(row))