def fun():
    try:
        l = [12,2,3,4]
        y = int(input("enter the number:"))
        return 1
    except:
        return 0 
    finally:
        print("hii,i am intelligent")

x = fun()
print(x)