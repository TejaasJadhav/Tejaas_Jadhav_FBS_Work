# # Find the missing number from a list containing numbers from 1 to N
# list=[]

# def findmiss(n):
#     list =[25,38,66,44]
#     for i in range(1,n+1):
#         if i not in list:
#             print(i,end=", ")

# n=int(input('Enter the value of N: '))
# findmiss(n)

#WAP to check whether two string is anagram or not


# str = "tejas" 
# str1 = "tejas"
# for i in str:
#     if i in str1:
#         pass
#     else:
#         break
# else:
#     print("alagram")

#WAP to find a common element from two list

li=["tejas", "om", "pradeep", "shubham"]
li2=["KK", "om", "GK", "john"]

for i in li:
    if i in li2:
        print(i)
    else:
        print("No common element")