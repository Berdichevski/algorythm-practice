a1, b1, a2, b2 = map(int, input().split())
ans = []

minSq = (a1 + a2) * max(b1, b2)
ans.append(a1+a2)
ans.append(max(b1,b2))

if ((a1 + b2) * max(b1, a2) < minSq):
    minSq = (a1 + b2) * max(b1, a2)
    ans[0] = a1 + b2
    ans[1] = max(b1, a2)

if ((b1 + b2) * max(a1, a2) < minSq):
    minSq = (b1 + b2) * max(a1, a2)
    ans[0] = b1 + b2
    ans[1] = max(a1, a2)

if ((b1 + a2) * max(a1, b2) < minSq):
    minSq = (b1 + a2) * max(a1, b2)
    ans[0] = b1 + a2
    ans[1] = max(a1, b2)

print(ans[0], ans[1])