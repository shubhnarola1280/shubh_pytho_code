x=4
y=3
def fun():
    x=5
    global y
    y=10
    print(x)

fun()
print(x)
print(y)