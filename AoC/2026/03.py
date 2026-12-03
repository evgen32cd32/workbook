with open('./data/advent2026/advent_03.txt','r') as f:
    #forest = []
    #for line in f.readlines():
    #    forest.append({j for j,c in enumerate(line) if c == '#'})
    #ans1 = 0
    #for i in range(len(forest)):
    #    for j1 in forest[i]:
    #        for j2 in forest[i]:
    #            diff = j2 - j1
    #            if diff <= 0 or diff > len(forest) - i - 1:
    #                continue
    #            if j1 in forest[i + diff] and j2 in forest[i + diff]:
    #                ans1 += 1
    forest = {i + j*1j for i,line in enumerate(f.readlines()) for j,c in enumerate(line) if c == '#'}
    ans1 = sum([1 for t1 in forest for t2 in forest if t1.real < t2.real and t1.imag == t2.imag and t2 + (t2 - t1)*1j in forest and t1 + (t2 - t1)*1j in forest])
    ans2 = sum([1 for t1 in forest for t2 in forest if t1.real < t2.real and t1.imag <= t2.imag and t2 + (t2 - t1)*1j in forest and t1 + (t2 - t1)*1j in forest])

# first answer
print(ans1)
# second answer
print(ans2)