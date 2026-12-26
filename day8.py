################ adding three numbers #############3
# num=[2,4,6,8,10,12,14]
# k=3
# for i in range(len(num) -k + 1):
#     total=0
#     for j in range(i, i+k):
#         total += num[j]
#     print(total)
########################### sliding window method #############
# num=[2,4,6,8,10,12,14,16,18,20,22,24,26,28,30,32]
# k=5
# window_sum=sum(num[:k])
# print(window_sum)
# for i in range(k, len(num)):
#     window_sum=window_sum -num[i - k] + num[i]
#     print(window_sum)
############# hash map in dict ######################
# class Hashmap:
#     def __init__(self):
#         self.size=10
#         self.table=[[] for _ in range(self.size)]
#     def hash_function(self,key):
#         return hash(key) % self.size
#     #insert
#     def insert(self,key,value):
#         index=self.hash_function(key)
#         for pair in self.table[index]:
#             if pair[0] == key:
#                 pair[1]=value
#                 return
#         self.table[index].append([key,value])   
#         #search of key
#     def search(self,key):
#         index=self.hash_function(key)
#         for pair in self.table[index]:
#             if pair[0] == key:
#                 return pair[1]
#             return "key is not found"
#         #delete a key
#     def delete(self,key):
#         index=self.hash_function(key)
#         for pair in self.table[index]:
#             if pair[0]==key:
#               self.table[index].remove(pair)
#               print("key deleted")
#               return
#             print("key not found")
#             #display hash map
#     def display(self):
#         for bucket in self.table:
#             for pair in bucket:
#                 print(pair[0],":",pair[1])
# h=Hashmap()
# #insert
# h.insert("name","Rama")
# h.insert("age",23)
# h.insert("city","Bengalore")
# #search
# print("hash map:")
# h.display()
# print("search",h.search("name"))
# #update
# h.insert("age",27)
# print("update age:",h.search("age"))
# #delete
# h.delete("city")
# print("after deletion:")
# h.display()                       
#################### Butterfly pattern ###############3
# evens = [x for x in range(1, 11) if x % 2 == 0] 
# odds = [x for x in range(1, 11) if x % 2 != 0]   
# n = len(evens)
# rows = list(range(1, n + 1)) + list(range(n - 1, 0, -1))
# for i in rows:
#     left = " ".join(f"{x:2d}" for x in evens[:i])
#     right = " ".join(f"{x:2d}" for x in odds[:i][::-1])
#     gap = "   " * (2 * (n - i))
#     print(f"{left}{gap} {right}")
########################### major element ###############
# number=[2,2,1,1,1,2,2]
# f={}
# for num in number:
#     if num in f:
#         f[num] += 1
#     else:
#         f[num]=1
# for num in f:
#     if f[num]>len(number)//2:
#         print("Majority element:",num)
#         break
#     #or
#     number=[2,2,1,1,1,2,2]
# f={}
# for num in number:
#     if num in f:
#         f[num] += 1
#     else:
#         f[num]=1
# print(f)
################## intersection #############
# num1=[1,2,2,1]
# num2=[2,2]
# for num1 in num2:
#     if num1==num2:
#         continue
# print(num1)
#################### len of substring ##################
# name="abcabcbcc"
# seen=set()
# left=0
# maximum=0
# for right in range(len(name)):
#     while name[right] in seen:
#         seen.remove(name[left])
#         left+=1
#     seen.add(name[right])
#     current_length=right - left + 1
#     maximum=max(maximum, current_length)
# print("Longest Substring Length:",maximum)



    













