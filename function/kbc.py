questios = [["which is your country :","india","new zeland","aus","usa",1],
            ["which is your landark :","india","new zeland","aus","usa",2],
            ["which is your country :","india","new zeland","aus","usa",1],
            ["which is your country :","india","new zeland","aus","usa",1],
            ["which is your country :","india","new zeland","aus","usa",1]]
level = [1000,2000,3000,5000]
money = 0
for i in range(0,len(questios)):
    que = questios[i]
    print(f"{que[i]}")
    print(f"1.{que[1]}    2.{que[2]}")
    print(f"3.{que[3]}    4.{que[4]}")
    x = int(input("enter the reply:"))
    if(x==que[5]):
        print(f"your answer is correct and get money {level[i]}  ")
        if(i==4):
            money = level[1]
    else:
        print("your answer is incorrect")
        break

        


