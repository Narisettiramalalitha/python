##################### Tuple ################
# a=(10)
# b=(20)
# print(a)
# print(b)
################### len tuple ################
# a=(1,2,3,4,5)
# print(len(a))

# name=("ramalalitha")
# print(len(name))
# print(name *2)
#################### Repeate ###############
# a=(10,20)
#print(a*2)
############### Search ################
# num=(10,20,30,40,50)
# print(20 in num)
# print(60 in num)
############################## SETS ######################
# n={"rama","lalitha","varshi","lalitha"}
# n.add("aswitha")
# print(n)
#################### Union ##########################
# a={10,20,30,40,50}
# b={40,50,60,70}
# result=a.union(b)
# print(result)

# a={10,20,30}
# b={20,30,40,}
# print(a | b)
################### interjection ##############33
# a={10,20,30}
# b={20,30,40,}
# print(a & b)

# a={10,20,30,40,50}
# b={40,50,60,70}
# result=a.intersection(b)
# print(result)
#################### Difference ###########
# a={10,20,30}
# b={20,30,40,}
# print(a - b)
# print(b-a)
############## Dictionary ##############
# std={
#     "name" :"Rama",
#     "age" :20,
#     "course" :"python",
# }
# print(std.keys())
# print(std.values())
####################### prime numbers in dict ###########
# prime_numbers={}
# for num in range(2, 21):
#     count = 0
#     for i in range(1, num + 1):
#         if num % i == 0:
#             count += 1
#     if count == 2:
#         prime_numbers[num] = "prime"
# print(prime_numbers)
##################### even/odd in dict ##############
# num={1,2,3,4,5}
# for i in num:
#     if i%2==0:
#         print(i,":","even")
#     else:
#         print(i,":","odd")
######################## Squares in dict ############3
# numbers={1,2,3,4,5}
# squares={num:num*num for num in numbers}
# print(squares)
################# Nested dict ##########
# std={
#     "std1":{
#         "name" :"Arun",
#         "age" :21,
#         "marks" :85
#     },
#     "std2":{
#         "name" :"Varshi",
#         "age" :22,
#         "marks" :85
#     },
#     "std3":{
#         "name" :"Rama",
#         "age" :21,
#         "marks" :95
#     },
# "std4":{
#     "name" :"Prassu",
#     "age" :22,
#     "marks" :90,
# }
# }
# print(std["std1"])
# print(std["std1"]["marks"])
# std["std1"]["marks"]=95
# print(std["std1"])
# std["std5"]={
#     "name":"Aswitha",
#     "age":22,
#     "marks":85
# }
# print(std)
# ########### frequency in dict #########
# numbers=[10,20,10,20,30,40]
# unique=set(numbers)
# print(unique)







