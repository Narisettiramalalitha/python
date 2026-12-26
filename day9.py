################### file handling ################
# file=open("student.txt","w")
# file.write("name:Rama\n")
# file.write("Age:20\n")
# file.write("course:python\n")
# file.close()
# print("Data saved successfully")
################# read() ##############
# file=open("student.txt","r")
# data=file.read()
# print(data)
# file.close()
##or###
# file=open("student.txt","r")
# data=file.read()
# data1=file.readline()
# data2=file.readlines()
# print(data)
# file.close()
################### append() ##############
# file=open("student.txt","a")
# file.write("city:Bangalore\n")
# file.close()
# print("Data saved successfully")
################# std id ##############
# file=open("studentId.txt","w")
# file.write("name:Rama\n")
# file.write("Age:20\n")
# file.write("course:python\n")
# file.write("Email:Rama123@gmail.com\n")
# file.write("Roll no:24NE1A42C4\n")
# file.write("Grade:S\n")
# file.close()
# print("Data saved successfully")
############# csv file #####################
# import csv
# student=[
#     ["name","Age","Marks"],
#     ["Rama",20,95],
#     ["Varshitha",21,90],
#     ["Pravalika",21,91]
# ]
# with open("student.csv","w",newline="") as file:
#     write=csv.writer(file)
#     write.writerows(student)
# print("CSV file created")
############## csv read() ############
# import csv
# with open("student.csv","r") as file:
#     reader=csv.reader(file)
#     for row in reader:
#         print(row)
############# Exception handling ############
# try:
#     a=int(input("Enter first number:"))
#     b=int(input("Enter second number:"))
#     result=a/b
#     print("result:",result)
# except ZeroDivisionError:
#     print("Cannot divide by zero")
# except ValueError:
#     print("please enter number only")    
# finally:
#     print("program execution completed")       
################## user ##############
# try:
#     a=int(input("Enter first number:"))
#     b=int(input("Enter second number:"))
#     result=a/b
#     print("result:",result)
# except ZeroDivisionError:
#     c=(input())
#     print(c) 
# finally:
#     print("program execution completed")    
############### Mutliple raise method ################
# try: 
#     age=int(input("Enter your age:"))
#     if age>=18:
#         raise ValueError("age must be 18 or above")
#     else:
#         print("you are not eligible")
# except ValueError:
#     print("you are eligible")
# finally:
#     print("program execution completed")   
###################### JSON ##############
# import json
# student={
#     "name":"varshi",
#     "age":21,
#     "course":"python"
# }
# data=json.dumps(student)
# print(data)
################# Load ##########
# import json
# data='{"name": "varshi", "age": 21, "course": "python"}'
# student=json.loads(data)
# print(student["name"])
################### library #############
# import math
# print(math.sqrt(25))
# print(math.factorial(5))
# print(math.ceil(4.2))
# print(math.floor(4.8))
# print(math.pi)
################# random ###############
# import random
# number=random.randint(1, 100)
# print("random number:",number)
############# random with 2 numbers ###########
# import random
# a, b = random.randint(1, 100), random.randint(1, 100)
# print(a, b)
############# random names ############3
# import random
# names = ["Aarav", "Meera", "Rohan", "Divya", "Karthik", "Ananya"]
# a= random.sample(names, 2)
# print(a)
############### guess random number ############
# import random
# secret = random.randint(1, 10)
# guess = int(input("Guess a number from 1 to 10: "))
# if guess == secret:
#     print("Correct! The number was 😍", secret)
# else:
#     print("Wrong! The number was 😒", secret)
############# Rock,Paper,Scissior #########
# import random
# options=["rock","paper","scissors"]
# computer=random.choice(options)
# user=input("choose rock,paper or scissors:").lower()
# print("computer chose:",computer)
# print("you chose:",user)
# if user==computer:
#     print("its a tie😍!")
# elif user=="rock" and computer=="scissors":
#     print("you win!")
# elif user=="paper" and computer=="rock":
#     print("computer won!")      
# elif user=="scissors" and computer=="paper":
#     print("you win😍!")
# else:
#     print("invalid choice!")
################### date and time ###############
# from datetime import datetime
# date_str = "2007-05-28"
# parsed = datetime.strptime(date_str, "%Y-%m-%d")
# reversed_date = parsed.strftime("%d-%m-%Y")
# print(reversed_date)
# #or
# date_str = "2007-05-21"
# reversed_date = "-".join(date_str.split("-")[::-1])
# print(reversed_date)

