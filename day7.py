################## problem solving #################
# num=[10,20,35,40]
# print(max(num))  
##or
# num=[10,20,35,40]
# largest=num[0]
# for num in num:
#     if num>largest:
#         largest=num
# print("Largest:",largest)
################## technical ##############
# num=[2,7,11,15]
# target=9
# for i in range(len(num)):
#     for j in range(i+1,len(num)):
#         if num[i]+num[j]==target:
#             print([i,j])
# ################### big(1) ##########
# num=[10,20,30,40]
# print(num[1])
################### big(o) ##########
# num=[10,20,30,40]
# for num in num:
#     print(num)
################### big(n2) ##########
# num=[10,20,30,40]
# for i in num:
#     for j in num:
#       print(i, j)
################# space complexity big(1) ###########
# num=[10,20,30,40]
# total=0
# for num in num:
#     total += num
# print(total)
#################### o(n) ############3
# num=[10,20,30,40]
# new=[]
# for num in num:
#     new.append(num*2)
# print(new)
############ Search element##############
# num=[10,50,60,40,30]
# search=60
# for num in num:
#     if search==num:
#         print("Element found!") 
##OR
# num=[10,20,30,40,50]
# search=40
# for i in range(len(num)):
#     if search==num[i]:
#         print("Element found at index:",i)
################## Two pointer ############
# num=[10,15,16,18,20]
# left=0
# right=len(num)-1
# while left < right:
#     num[left],num[right]=num[right], num[left]
#     left += 1
#     right -= 1
#     print(num)
############# palindrome in two pointer ###############
# s=input("Enter the name:")
# left=0
# right=len(s)-1
# while left < right:
#    if s[left]!=s[right]:
#         print("not a palindrome")
#         break
#    left += 1
#    right -= 1
# else:
#     print("palindrome") 
##or
# s=input()
# left=0
# right=len(s)-1
# while left < right:
#    if s[left]!=s[right]:
#         print("not a palindrome")
#         break
#    left += 1
#    right -= 1
# else:
#     print("palindrome")
######################### profit ##########
# p=[7,1,5,3,6,4]
# max_profit=0
# for i in range(len(p)):
#     for j in range(i+1,len(p)):
#         profit=p[j]-p[i]
#         if profit > max_profit:
#             max_profit=profit
# print("Maximum Price:",max_profit)
################ sorted order ##############
# num1=[1,2,3,0,0,0]
# m=3
# num2=[2,5,6]
# n=3
# num1=num1[:m]+num2
# num1.sort()
# print(num1)
################### two pointer sorted order ############
# num1=[1,2,3,0,0,0]
# m=3
# num2=[2,5,6]
# n=3
# num1=num1[:m]+num2
# l=0
# r=len(num1)-1
# while l<r:
#     num1[l],num1[r]=num1[r],num1[l]
#     break
# l += 1
# r += 1
# num1.sort()
# print(num1)
############### reverse string #############
# s=input("Enter:")
# word=s.split()
# for ch in word:
#     print(ch[::-1],end=" ")
############# unique in duplicates ###########
# num=[1,1,1,2,2,3,4,4,5]
# unique=[]
# for num in num:
#     if num not in unique:
#         unique.append(num)
#print(unique)

