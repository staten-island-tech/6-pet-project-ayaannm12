import random
from time import *

running = True
dig = random.randint(1,100)
stath = 100
statf = 100
statj = 100
statu = 100

pn = input("whats your pets name?? ").lower()
print("the sim has begun")
print("______________________________")

while running == True:
    do1 = input("what do u wanna do rn?? play, feed, sleep, nothing: ").lower().strip()
    if do1=="play":
        print("u played with",pn)
        stath = stath - 10
        statf = statf - 5
        statj = statj + 10
        statu = statu - 5
        print("stats now:",stath,statf,statj,statu)
    elif do1=="feed":
        print("u fed",pn)
        statf = statf + 15
        statj = statj - 5
        print("stats now:",stath,statf,statj,statu)
    elif do1=="sleep":
        print(pn,"is sleeping")
        sleep(1)
        stath = stath + 20
        statj = statj - 5
        print("stats now:",stath,statf,statj,statu)
    elif do1=="nothing":
        print("u did nothing...")
        stath = stath - 2
        statf = statf - 2
        statj = statj - 2
        statu = statu - 2
        print("stats now:",stath,statf,statj,statu)
    else:
        print("bro what are u typing")

    if stath<=0 or statf<=0 or statj<=0 or statu<=0:
        print(pn,"is ded 💀 game over")
        running=False