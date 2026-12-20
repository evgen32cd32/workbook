from math import sqrt

with open('./data/advent2026/advent_08.txt','r') as f:
    inp = f.readlines()
    orig_seed = inp[0].split()[-1]
    start = int(inp[1].split()[-1])
    l = int(inp[2].split()[-1])

seed = orig_seed + orig_seed[0]
i = 1
while len(seed) < start + l - 1:
    seed += seed[i+i:i-1:-1]
    i += 1

ans1 = seed[start-1:start-1+l]

def rec(start, l, rv):
    if len(seed) >= start + l:
        if rv:
            return seed[start-2+l:start-2:-1]
        else:
            return seed[start-1:start-1+l]
    last_it = int(sqrt(((start-1 + l) - len(orig_seed))*2))
    maxl = last_it * (last_it + 1) // 2 + len(orig_seed)
    offset = maxl - start + 1 - l
    while offset < 0:
        last_it += 1
        maxl = last_it * (last_it + 1) // 2 + len(orig_seed)
        offset = maxl - start + 1 - l
    if offset + l <= last_it:
        return rec(last_it + offset, l, not rv)
    if not rv:
        return rec(last_it - 1, offset + l - last_it, not rv) + rec(last_it + offset, last_it - offset, not rv)
    if rv:
        return rec(last_it + offset, last_it - offset, not rv) + rec(last_it - 1, offset + l - last_it, not rv)


ans2 = rec(start + 100000000000000, l, False)

# first answer
print(ans1)
# second answer
print(ans2)