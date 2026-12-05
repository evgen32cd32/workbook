from functools import partial

class timer:
    def __init__(self, n = 0):
        self.n = n
        self.s = str(n)

def a(a,t):
    # [a]
    if len(t.s) == 4:
        return t
    s = t.s + a
    n = int(s)
    return timer(n)

def ma(a,t):
    # [*a]
    n = t.n * int(a)
    if n // 10000 > 0:
        return t
    return timer(n)

def da(a,t):
    # [/a]
    t.n //= int(a)
    t.s = str(t.n)
    return t

def arrow(a,b,t):
    # [a->b]
    s = [b if c == a else c for c in t.s]
    while len(s) > 1 and s[0] == '0':
        s = s[1:]
    t.s = ''.join(s)
    t.n = int(t.s)
    return t

def octal(t):
    # [oct]
    ns = oct(t.n)[2:]
    if len(ns) > 4:
        return t
    return timer(int(ns))

def bksp(t):
    # [bksp]
    t.n //= 10
    t.s = str(t.n)
    return t

buttons = []
with open('./data/advent2026/advent_05.txt','r') as f:
    for button in f.readline().split():
        if button[2] == ']':
            buttons.append(partial(a,a=button[1]))
            continue
        if button[1] == '*':
            buttons.append(partial(ma,a=button[2]))
            continue
        if button[1] == '/':
            buttons.append(partial(da,a=button[2]))
            continue
        if button[2] == '-':
            buttons.append(partial(arrow,a=button[1],b=button[4]))
            continue
        if button == '[oct]':
            buttons.append(octal)
            continue
        if button == '[bksp]':
            buttons.append(bksp)

ans1 = sum({b3(t=b2(t=b1(t=timer()))).n for b1 in buttons for b2 in buttons for b3 in buttons})

to_check = [0]
checked = {0}
while len(to_check) > 0:
    n = to_check.pop()
    for b in buttons:
        newn = b(t=timer(n)).n
        assert(newn // 10000 == 0)
        if newn not in checked:
            checked.add(newn)
            to_check.append(newn)

ans2 = sum(checked)

# first answer
print(ans1)
# second answer
print(ans2)