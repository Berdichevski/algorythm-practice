num = []
for i in range (4):
    num.append(input())

    temp_num = ""
    for j in (num[i]):
        if (j != '(') and (j != ')') and (j != '-'):
            temp_num += j
    num[i] = temp_num

    if num[i][0] == '+':
        num[i] = num[i][2:]
    elif len(num[i]) > 7:
        num[i] = num[i][1:]
    else:
        num[i] = '495' + num[i]

for i in range (3):
    if num[i+1] == num[0]:
        print("YES")
    else:
        print("NO")