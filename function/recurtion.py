# def factorial(x):
#     if(x==1 or x==0):
#         return 1
#     else:
#         return x * factorial(x-1)

# x = int(input("enter the number"))
# print(factorial(x))

# fibonci seq

def fibonaci(x):
    if(x==0):
        return 0
    elif(x==1):
        return 1
    else:
        return fibonaci(x-1) + fibonaci(x-2)
    
x = int(input("enter the number:"))
print(fibonaci(x))