################## Function #####################3
# def math():
#     a=20
#     b=30
#     result= a+b,a*b,a-b,a%b,a/b
#     print(result)
# math()
####################### even/odd ######################
# def even() :
#     a= int(input("enter a number:"))
#     if a%2 == 0:
#         print("even")
#     else:
#         print("odd")
# even()
# even()
# even()
# even()
################## std marks ################ 
# def std(std_name,marks):
#     print("std name:",std_name)
#     print("std marks:",marks)
# std("Ramalalitha", 98)
# std("Varshitha", 91)
################ std marks with Id #############
# def std(std_Id,marks):
#     print("std Id:",std_Id)
#     print("std marks:",marks)
# std("101", 98)
# std("102", 91)
##############3 square ###############3
# def sqrt(a,b):
#     return a * a,b * b
# result= sqrt(10,20)
# print("result:",result)
###################### keywords ################
# def student(name, age, marks):
#     print("name:",name)
#     print("age:",age)
#     print("marks:",marks)
# student(name="Ramalaitha", age=20, marks=98)
##################### args* #######################
# def add(*number):
#     print(number)
# add(10,20,30)
##################### index args ###############
# def add(*number):
#     print(number[0])
# add(10,20,30)
################### loop args ################
# def add(*number):
#     for i in range(1):
#         print(number[0:2])
# add(10,20,30,40)
########### avg #############
# def avg(*numbers):
#     t=0
#     l=len(numbers)
#     for i in range(l):
#         t=t+numbers[i]
#         avg=t/l
#     return avg
# avg=avg(10,20,30,40,50)
# print("avg:",avg)
####################### kwargs** ###########
# def std(**kwargs):
#     print(kwargs)
# std(name="Ramalalitha",age=20,marks=98,course="python", city="Hyd") 
################### keywords ##########
# def std(**kwargs):
#     print("name:", kwargs["name"])
#     print("age:", kwargs["age"])
#     print("city:", kwargs["city"])
#     print("course:", kwargs["course"])
# std(name="Ramalalitha",age=20,marks=98,course="python", city="Hyd") 
################## keywords in loops ###########
# def std(**kwargs):
#     for key,values in (kwargs.items()):
#         print(key,":",values)
# std(name="Ramalalitha",age=20,marks=98,course="python", city="Hyd") 
################### calculate bill ##########
# def items(**kwargs):
#     t=0
#     for key, values in (kwargs.items()):
#         print(key,":",values)
#         t += values
#     print("t:",t)
# items(eraser=50,pen=5,book=30,pencil=10,papers=20)

################### lambda in map ###########
# number=[10,20,30,40,50]
# result=list(map(lambda x:x + 5,number))
# print(result)
############### uppercase and lowercase ###########
# names=["Rama","aswitha","varshi","teju"]
# def uppercase(name):
#     return name.upper()
# result=map(uppercase, names)
# print(list(result))
#################  without filter #################
# numbers=[10,20,30,40,50]
# result=[]
# for num in numbers:
#     if num>25:
#         result.append(num)
# print(result)
################## with filter #########
# numbers=[10,20,30,40,50]
# def check(num):
#     return num>25
# result=filter(check,numbers)
# print(list(result))
############### even or odd #####
# numbers=[10,20,30,40,50,7,9,15,17,21,5]
# def check(num):
#     return num%2!=0
# result=filter(check,numbers)
# print(list(result))
#################### zip ##############
# names=["rahul","arun",'priya']
# marks=[85,90,78]
# age=[20,22,23]
# result=list(zip(names,marks,age))
# print(result)
################# for loop #########
# names=["rahul","arun",'priya']
# marks=[85,90,78]
# age=[20,22,23]
# for names,age,mark in zip(names,age,marks):
#     print(names,age,mark)
################### variable scope ##########
# x=100
# def display():
#     y=200
#     print(x)
#     print(y)
# display()
# print(x)    
################## model #############
# import calculator
# print(calculator.add(10,5))
# print(calculator.sub(10,5))
# print(calculator.mul(10,5))



















































#
