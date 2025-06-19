n = int(input())
prev = float(input())

max_freq = 4000.0
min_freq = 30.0

for i in range (n-1):
    freq, prop = map(str, input().split())
    freq = float(freq)
    if ((prev > freq) and (prop == "closer")) or ((prev < freq) and (prop == "further")):
        res = (prev + freq)/2
        max_freq = min(res, max_freq)
    elif ((prev < freq) and (prop == "closer")) or ((prev > freq) and (prop == "further")):
        res = (prev + freq) / 2
        min_freq = max(res, min_freq)

    prev = freq

print(min_freq, max_freq)