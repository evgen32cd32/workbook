from collections import Counter

with open('./data/advent2026/advent_01.txt','r') as f:
    data = sorted([(c,a) for a,c in Counter(int(line) for line in f.readlines()).items()],reverse=True)
# first answer
print(data[0][1]*data[1][1]*data[2][1])
# second answer
print(data[-1][1]*data[-2][1]*data[-3][1])