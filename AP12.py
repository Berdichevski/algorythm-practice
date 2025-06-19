def seqType(prevEl,el, flagC, flagA, flagWA, flagD, flagWD, flagR):
    if (el > prevEl):
        if flagD or flagWD:
            flagD = False
            flagWD = False
            flagR = True
        elif flagC:
            flagC = False
            flagWA = True
        elif not flagWA:
            flagA = True
    #если ни одно условие не выполнилось, значит поледовательность как была WA, так и остается или:
    elif (el < prevEl):
        if flagA or flagWA:
            flagA = False
            flagWA = False
            flagR = True
        elif flagC:
            flagC = False
            flagWD = True
        elif not flagWD:
            flagD = True
    #аналогично
    elif (el == prevEl):
        if flagD:
            flagD = False
            flagWD = True
        elif flagA:
            flagA = False
            flagWA = True
        elif (not flagWA) and (not flagWD):
            flagC = True

    return flagC, flagA, flagWA, flagD, flagWD, flagR

flagC, flagA, flagWA, flagD, flagWD, flagR = False,False,False,False,False,False
prevNum = int(input())
if prevNum == -2000000000:
    print("RANDOM")
    num = prevNum
else:
    num = int(input())
    if num == -2000000000:
        print("CONSTANT")

while (num != -2000000000):
    if (not flagR):
        flagC, flagA, flagWA, flagD, flagWD, flagR = seqType(prevNum, num, flagC, flagA, flagWA, flagD, flagWD, flagR)
        prevNum = num
    num = int(input())


if flagC: print("CONSTANT")
if flagA: print("ASCENDING")
if flagWA: print("WEAKLY ASCENDING")
if flagD: print("DESCENDING")
if flagWD: print("WEAKLY DESCENDING")
if flagR: print("RANDOM")


