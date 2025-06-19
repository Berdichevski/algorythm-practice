troom, tcond = map(int, input().split())
mode = input()
if ((mode == 'freeze') or (mode == 'auto')) and (troom > tcond):
    print(tcond)
if ((mode == 'heat') or (mode == 'auto')) and (troom < tcond):
    print(tcond)
else:
    print(troom)