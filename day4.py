################# LIST ###############################
# name=["Ramalalitha","varshitha","prasanna"]
# print(name)
################# list properties ####################
# world=["rama","varshi",96,"friends"]
# world2=["rama","prassu",95,"friends"]
# add=world+world2
# print(add)
# world=[1,4,3,1,3,4,5,6,2]
# print(world)
############## list indexing and slicing #############
# friuts=["apple","banana","mango","orange","grape"]
# print(friuts[0])
# print(friuts[:0])
# print(friuts[:-1])
# print(friuts[3:4])
# friuts.extend(["rama","varshi","aswitha"])
# print(friuts.extend)
########## or ###########@@@@@@
# world1=["rama","varshi",96,"friends"]
# world2=["rama","prassu",95,"friends"]
# world=[1,4,3,1,3,4,5,6,2]
# print(world)
# world1.append("teju")
# print(world1)
############### or #####@@@@@@@@
# number=[10,20,30,40,50,60,70]
# print(number[:1])
# print(number[:3])
# print(number[0:1])
# print(number[:-1])
# print(number[::2])
################## insert #############
# fruits=["apple","banana","orange","mango"]
# fruits.insert(0,"cherry")
# print(fruits)
############### Extend ##############
# fr=["a","b","c","D","E","F"]
# fr.remove("D")
# print(fr)
################ pop ############
# num=[10,20,30,40]
# x=num.pop(1)
# print(x)
# print(num)
############## sort ############
# num=[10,35,48,50,90,20,30,40]
#  num.sort(reverse=True)
# print(num)
########### or ######@@@@@@@@@@
# num=["R","A","M","A","L","A","L","I","T","H","A"]
# num.sort(reverse=True)
# print(num)

################## Traversing List ##########
# std=["rama","varshi","potti"]
# for name in std:
#     print(name)
###### or #####@@@@@@
# num=[10,20,30,40]
# i=0
# while i < len(num):
#     print(num[i])
#     i=i+1
############## max/min ##################
# num=[10,20,30,40,50,60,70,80,90,100]
# print(max(num))
# print(min(num))

# ################ largest/smallest ###############
# number=[10,20,39,48,59,69,78,90]
# largest=number[]
# for num in number:
#     if num>largest:
#         largest=largest-1
#         largest=num
#         smallest=number[0]
# for num in number:
#     if num<smallest:
#         smallest=num
# print("largest:",largest,"smallest:",smallest)

# number=[10,20,39,48,59,69,78,90]
# smallest=number[0]
# for num in number:
#     if num<smallest:
#         smallest=num
# print("smallest:",smallest)
######################## all print ###############
# students=[
#     ["Rahul",85,90],
#     ["Arun",75,80],
#     ["varshi",95,92]
# ]
# print(students[0][1])
# print(students[1])
# print(students[2])
# for i in range(len(students)):
#     for j in range(0,len(students)):
#         print(students[i][j],end=" ")
#     print()
    ################ even/odd ##################
# for i in range(1,11):
#     if i%2==0:
#        print("even",i)
#     else:
#        print("odd:",i)
################### search ###################
# numbers = [10, 25, 30, 45, 50]
# target = 30

# if target in numbers:
#   print("Number found!")
# else:
#   print("Number not found.")

##################### find index ############
# num=[10,20,30,40,50,30,40,30]
# revmove=30
# num.remove(30)
# print(num.)
##################### Two Sum ############
# num=[128,126,247,387,496,27,29]
# target=523
# for i in range(len(num)):
#     for j in range(i+1,len(num)):
#         if num[i]+num[j]==target: 
#             print([i,j])
######### second largest ##########
# nums=[128,126,247,387,496]
# second_largest=sorted((nums))[-2]
# print(second_largest)
# second_smallest=sorted((nums))[2]
# print(second_smallest)





