# def wish():
#     print("Hello Python")
# wish()
#
#
# def handlemultiple(*args):
#     for arg in args:
#         print(arg,end=" ")
#     print()
# handlemultiple('Hi','My','name','is','Manideep')
#
#
# def keyargsfun(**args):
#     # print(args.keys())
#     # print(args.values())
#     # print(args.items())
#     for key,value in args.items():
#         print(f"{key}={value}")
#
#
#
# keyargsfun(name="Manideep",age=27)
#
#
#
# square_value = lambda arg: arg*arg
#
# print(square_value(2))

# def func(a,b=[]):
#     # if b is None:
#     #     b=[]
#     b.append(a)
#     return b
#
# print(func(5))
# print(func(8))

# def calculate_expenses(expenseslist):
#     total = 0
#     for i in expenseslist:
#         total += i
#     return total
#
# ManiExpensesList = [100,1200,1500,2500]
# DeepExpensesList = [7000.800,500,900,580]
#
# Mani_total = calculate_expenses(ManiExpensesList)
# print("Total",Mani_total)
#
#
# def test(llist=[]):
#     llist[1] = 50
#     return llist
#
# test_list = [10,20,30,40]
#
# print(test(test_list))
# print(test_list)





