######################## while loop ##################
# i=1
# while i<=5:
#     print("Hii Ramalalitha")
#     i=i+1
############### break ###################
# av=5
# x=int(input("How many candies you want?:"))
# i=1
# while i<=x:
#     if i>av:
#         break
#     print("Candy")
#     i +=1
# print("Bye")

################### continue ##########
# for i in range(1,10):
#     if i%3==0 or i%5==0:
#         continue
#     print(i)
##################### pass ###############
# for i in range(1,6):
#     if i==3:
#         pass

#     print(i)

######################### String ##############

# name="I love only me"
# new_name=name.replace("only","more")
# print(new_name)
############# List #############
# name="Ramalalitha"
# result=name.split()
# print(result)

################### char traversal looppppp #######
# world="sairam"
# for i in range(len(world)):
#     print(i,world[-i])
# world="mam"
# rev=0
# for ch in world:
#     rev=world
#     if rev==world:
#         print("Palindrome")
#     else:
# #         print("not")
# def is_palindrome(s):
#     return s == s[:-1]
############# palindrome ###################
# def is_palindrome(s):
#     return s == s[::-1]
# print("palindrome")
# print("not palindrome")  
# word=input("Enter the name:")
# rev=word[::-1]
# if word==rev:
#     print("Palindrome")
# else:
#     print("Not Palindrome")
######### count #########################
# from collections import Counter
# import re
# text = "Python is great, and Python is easy to learn! Learn Python."
# words = re.findall(r'\b\w+\b', text.lower())
# word_counts = Counter(words)
# repeated_words = {word: count for word, count in word_counts.items() if count > 1}
# print(repeated_words)
############## non repeting ##########
# world="rama"
# for ch in world:
#     print(ch,"appers",world.count(ch), "times")
# word="swiss"
# for ch in word:
#     if word.count(ch)==1:
#         print("First non-repeting char:",ch)






















