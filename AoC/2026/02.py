with open('./data/advent2026/advent_02.txt','r') as f:
    data = f.readline()
    d = {c:i for i,c in enumerate('roygbv')}
    ans1 = 0
    curi = 0
    for c in data:
        newi = d[c]
        diff = newi - curi
        ans1 += diff
        if diff <= 0:
            ans1 += 6
        curi = newi
    #g is missing
    ans2 = len(data)*6 - 1 - 1 - 2 - 1


# first answer
print(ans1)
# second answer
print(ans2)