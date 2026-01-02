# for num in range(1,11):
#     print(num)

# for num in range(1,21):
#     if num%2 == 0:
#         print(num)

# givenNum = input("Enter number")
# val =0
# for num in range(1,int(givenNum)+1):
#     val = val + num
#
# print(val)

# givenNum = input("Enter a Number: ")
# for num in range(1,11):
#     print(givenNum , "X" , str(num) , "=" , int(givenNum) * num)


# givenDigit = int(input("Enter a Number: "))
# initVal = 0
# digitA = 12345
#
# while digitA > 0:
#     initVal += 1
#     digitA //= 10
#
# print(initVal)

# number = 151
# numberCopy = number
# rev = 0
#
# while number > 0:
#     rev = rev * 10 + number % 10
#     number //= 10
#
# if rev == numberCopy:
#     print("Entered Number is a palindrome")
# else:
#     print("Entered Number is not a palindrome")


# for i in range(1,6):
#     for j in range(i):
#         print("*", end= " ")
#     print()


# for num in range(1,6):
#     print('*'*num)


# for i in range(1,6):
#     for j in range(i):
#         print(i, end= " ")
#     print()

# for i in range(1,6):
#     for j in range(1,i+1):
#         print(j,end = " ")
#     print()


# for i in range(5,0,-1):
#     for j in range(i):
#         print("*", end= " ")
#     print()

# list1 = [1,2,3,4,5]
# sum1 = 0
# for num in list1:
#     sum1 += num
# print(sum1)


# str1 = "Manideep"
# count = 0
#
# for ele in str1:
#     if ele in "aeiou":
#         count += 1
# print(count)


# list1 = [10,18,16,78]
# maxVal = list1[0]
# for num in list1:
#     if num > maxVal:
#         maxVal = num
# print(maxVal)
# n= 7
# for i in range(1,n):
#     for j in range(1,n-i):
#         print(end=" ")
#     for k in range(i):
#         print("*",end=" ")
#     print()

# print("_",end=" ")
# print("*")




list1 = [2500,2600,6500,8520,7410]
total = 0
for num in list1:
    total += num
print(total)


