#Age Calculator in Python.

from datetime import date

print("Welcome To Age Calculator")
birth_year= int(input("Enter your Birth Year :"))
current_year= date.today().year
age= current_year-birth_year
print("Your Age is : ", age , "years")