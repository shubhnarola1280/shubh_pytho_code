import time
t = time.strftime('%H:%M:%S')
# print(t)
hour = int(time.strftime('%H'))
hour = int(input("enter the number :"))


if(hour>=0 and 12>hour):
    print("good morning");
elif(20>hour):
    print("good after noon")
else:
    print("good")