def printer(barcode):
    n = max(len({c for c in barcode if c != '?' and c != '\n'}),1)
    while(True):
        flag = True
        for i in range(n):
            if len({c for c in barcode[i::n] if c != '?' and c != '\n'}) > 1:
                flag = False
                break
        if flag:
            return n
        n += 1

with open('./data/advent2026/advent_04.txt','r') as f:
    ans1 = 0
    trueBarcode = ''
    for barcode in f.readlines():
        ans1 += printer(barcode)
        if barcode[-1] == '\n':
            trueBarcode = trueBarcode + barcode[:-1]
        else:
            trueBarcode = trueBarcode + barcode
    ans2 = printer(trueBarcode)

# first answer
print(ans1)
# second answer
print(ans2)