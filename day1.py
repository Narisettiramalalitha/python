############# * pyramid ############
# rows = 5
# for i in range(1, rows + 1):
#     spaces = " " * (rows - i)
#     stars = "*" * (2 * i - 1)
#     print(spaces + stars)
### anthor method @@@@@@@
# rows = 5
# for i in range(1, rows + 1):
#     spaces = " " * (rows - i)
#     stars = "*" * (2 * i - 1) 
#     print(spaces + stars)
#     for j in range(1,i+1):
#         spaces = " " * (i - rows)
#         stars = "*" * (2 * i - rows) 
########### reverse pyramid ###########3
# rows = 5
# for i in range(rows, 0, -1):
#     spaces = " " * (rows - i)
#     stars = "*" * (2 * i - 1)
#     print(spaces + stars)
############# number pyramid ##########
# rows = 5
# for i in range(1, rows + 1):
#     #Print leading spaces
#     print(" " * (rows - i), end="")
#     #Print numbers from 1 to i
#     for j in range(1, i + 1):
#         print(j, end=" ")
#     print()
################# alphabets pyramid #############
# n=5
# for i in range(1,n+1):
#     for j in range(5 - i):
#         print(" ",end=" ")
#     for j in range(1,i+1):
#         print(chr(64+j),end=" ")
#     for j in range(i-1,0,-1):
#         print(chr(64+j),end=" ")
#     print(" ")
# print()
################### number pyramid #############
# n=5
# for i in range(1,n+1):
#     for j in range(5 - i):
#         print(" ",end =" ")
#     for j in range(1, i+1):
#         print(j, end =" ")
#     for j in range(i-1, 0,-1):
#         print(j, end=" ")
#     print(" ")
# print()
################## square pattern ################
# for i in range(4):
#     print("python " * 4)
#     print()
#####################alphabet rev pattern ####################
# n = 6
# for i in range(n, 0, -1):
#     for j in range(i):
#         print(chr(65 + j), end=" ")
#     print()
# ################## Star pattern #####################
# star = [
#     "          *          ",
#     "         ***         ",
#     "        *****        ",
#     "*********************",
#     "  *****************  ",
#     "    *************    ",
#     "     ***********     ",
#     "    *****   *****    ",
#     "   ***         ***   ",
#     "  *               *  "
# ]
# print("\n".join(star))
############## name pattern ##########
# for i in range(1, 4):
#     print(" " * (i) +  "Ramalalitha " )
# print()

########## Title capital ###############
# text = "i like python"
# print(text.title())


################## ABC-->BCD & XYZ-->YZA ###############
# name = input()
# for ch in name:
#     if ch == 'Z':
#         print('A', end="")
#     else:
#         print(chr(ord(ch) + 1), end="")
# print()


############## Tpo sir ##############
# name=input()
# for i in range(1,len(name)+1):
#     print(name[:i],end="")
#     print()

################ prime pattern ################
# primes = [n for n in range(2, 26) if all(n % i != 0 for i in range(2, n))]
# print("Primes:", primes)
# for i in range(1, len(primes) + 1):
#     print(" " * (len(primes) - i) + " ".join(map(str, primes[:i])))
# total = sum(primes)
# print("Sum:", total, "-> Even" if total % 2 == 0 else "-> Odd")
########## or #########@@@@@
# num = 2
# for i in range(1, 4):
#     if i == 1:
#         count = 1
#     elif i == 2:
#         count = 3
#     else:
#         count = 5
#     for j in range(3 - i):
#         print("   ", end="")
#     printed = 0
#     while printed < count:
#         prime = True
#         for k in range(2, num):
#             if num % k == 0:
#                 prime = False
#                 break
#         if prime:
#            print(f"{num:2}",end=" ")
#            printed += 1
#         num += 1
#     print()
########### or #########@@@@@
# primes = [n for n in range(2, 26) if all(n % i != 0 for i in range(2, n))]
# print("Primes:", primes)
# slices = [(0, 1), (1, 4), (4, len( primes))]
# for idx, (start, end) in enumerate(slices):
#     print("  " * (2 - idx) + " ".join(map(str, primes[start:end])))
# total = sum(primes)
# print("Sum:", total, "-> Even" if total % 2 == 0 else "-> Odd")
##################### prime number logic ##################
# for num in range(1, 50):
#     if num > 1:
#         for i in range(2, num):
#             if num % i == 0:
#                 break
#         else:
#             print(num)
           



# start, end = map(int, input().split())

# p = [i for i in range(start, end + 1) if is_prime(i)]
# c = len(p)
# size = math.ceil(math.sqrt(c))
# k = 0

# for i in range(size):
#   for j in range(size):
#     val = p[k] if k < c else 0
#     if k < c:
#       k += 1
#     print(f"{val:4d}", end=" ")
#   print()
############ square prime ##################
# import math
# def is_prime(n):
#     if n < 2:
#         return False
#     for i in range(2, math.isqrt(n) + 1):
#         if n % i == 0:
#             return False
#     return True
# start, end = map(int, input().split())
# p = [i for i in range(start, end + 1) if is_prime(i)]
# c = len(p)
# size = math.ceil(math.sqrt(c))
# k = 0
# for i in range(size):
#     for j in range(size):
#         val = p[k] if k < c else 0
#         if k < c:
#             k += 1
#         print(f"{val:4d}", end=" ")
#     print()

################# House pattern #################
# n = 5
# for i in range(1, n + 1):
#     print("  " * (n - i) + " ".join("A" * (2 * i - 1)))
# for i in range(3):
#     print("    A       A    ")
# print(" ".join("A" * 9))

############### mix of alpabets and number ##########
# s =input("enter the string:")
# i=0
# part=""
# while i<len(s):
#     if s[i].isalpha():
#         char=s[i]
#         i +=1
#         num=""
#         while i<len(s) and s[i].isdigit():
#             num += s[i]
#             i +=1
#         count =int(num)
#         for j in range(count):
#             if j % 2 == 0:
#                 part += char.upper()
#             else:
#                 part += char.lower()
# print("output:", part)
############### Butterfly pattern ###############
# evens = [x for x in range(1, 11) if x % 2 == 0] 
# odds = [x for x in range(1, 11) if x % 2 != 0]   
# n = len(evens)
# rows = list(range(1, n + 1)) + list(range(n - 1, 0, -1))
# for i in rows:
#     left = " ".join(f"{x:2d}" for x in evens[:i])
#     right = " ".join(f"{x:2d}" for x in odds[:i][::-1])
#     gap = "   " * (2 * (n - i))
#     print(f"{left}{gap} {right}")
############ rectangle pattern #######
# for i in range(6):
#     print("*" * 6)