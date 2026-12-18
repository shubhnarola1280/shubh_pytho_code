# x = input("enter the number :")
# print("the table is {x}")

# try:
#     for i in range(1,11):
#         print(f"{int(x)} X {i} =",int(x)*i)

# except:
#     print("not valide")

try:
    n = int(input("enter the number:"))
    x = [1,2]
    print(x[n])
except ValueError:
    print("not valide")
except IndexError:
    print("not index")
