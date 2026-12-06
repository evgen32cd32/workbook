from math import sqrt
from functools import reduce

class Node:
    def __init__(self, v):
        self.value = v
        self.neighbours = []
        self.coords = None

nodes = {}

with open('./data/advent2026/advent_06.txt','r') as f:
    for line in f.readlines():
        x,ar = line.split('-')
        v = int(x)
        if v not in nodes:
            nodes[v] = Node(v)
        for c in ar.split(','):
            nb = int(c)
            if nb not in nodes:
                nodes[nb] = Node(nb)
            nodes[v].neighbours.append(nb)
            nodes[nb].neighbours.append(v)

wl = int(sqrt(len(nodes))) - 1
cornerns = [node for node in nodes.values() if len(node.neighbours) == 2]
total_visited = []
for corner in cornerns:
    visitied = {corner.value}
    to_visit = [corner.value]
    for _ in range(wl):
        new_to_visit = []
        for tv in to_visit:
            for n in nodes[tv].neighbours:
                if n not in visitied:
                    visitied.add(n)
                    new_to_visit.append(n)
        to_visit = new_to_visit
    total_visited.append(visitied)

ans1 = reduce(lambda a,b: a & b, total_visited).pop()

node_c = {}
start = cornerns[0]
start.coords = (0,0)
node_c[(0,0)] = start
nodes[start.neighbours[0]].coords = (0,1)
node_c[(0,1)] = nodes[start.neighbours[0]]
nodes[start.neighbours[1]].coords = (1,0)
node_c[(1,0)] = nodes[start.neighbours[1]]
visitied = {start.value, start.neighbours[0], start.neighbours[1]}

i = 1
while(True):
    flag = True

    if (0,i) in node_c:
        sx = set(node_c[(0,i)].neighbours).difference(set(node_c[(1,i-1)].neighbours))
        if len(sx) > 0:
            flag = False
            x = sx.pop()
            node_c[(0,i+1)] = nodes[x]
            nodes[x].coords = (0,i+1)
            visitied.add(x)
        sy = set(node_c[(i,0)].neighbours).difference(set(node_c[(i-1,1)].neighbours))
        if len(sy) > 0:
            flag = False
            y = sy.pop()
            node_c[(i+1,0)] = nodes[y]
            nodes[y].coords = (i+1,0)
            visitied.add(y)

    for j in range(i):
        if (j,i-j) not in node_c or (j+1,i-j-1) not in node_c:
            continue
        flag = False
        a = node_c[(j,i-j)]
        b = node_c[(j+1,i-j-1)]
        for x in (set(a.neighbours) & set(b.neighbours)):
            if x not in visitied:
                node_c[(j+1,i-j)] = nodes[x]
                nodes[x].coords = (j+1,i-j)
                visitied.add(x)
    i += 1
    if flag:
        break

def solver2():
    modifiers = [(0,1,1,0),(0,-1,1,0),(0,1,-1,0),(0,-1,-1,0),(1,0,0,1),(-1,0,0,1),(1,0,0,-1),(-1,0,0,-1)]
    x1,y1 = nodes[1].coords # 47,30
    x2,y2 = nodes[2].coords # 29,59
    x3,y3 = nodes[3].coords # 56,35
    ans2 = set()
    for a1,b1,a2,b2 in modifiers:
        c1 = 47 - a1*x1 - b1*y1
        c2 = 30 - a2*x1 - b2*y1
        if 29 - a1*x2 - b1*y2 == c1 and 59 - a2*x2 - b2*y2 == c2 and 56 - a1*x3 - b1*y3 == c1 and 35 - a2*x3 - b2*y3 == c2:
            x,y = nodes[2026].coords
            return (a1*x + b1*y + c1, a2*x + b2*y + c2)

ans2 = solver2()

# first answer
print(ans1)
# second answer
print(ans2)