import math

k = math.log(45/43)

def f(x):
    return 2000 - (42000 / math.exp(k*x))


print(k)

print(math.exp(k*1499))
print(42000 / math.exp(k*1499))


print(math.exp(k*1500))
print(42000 / math.exp(k*1500))
 
# for x in range(1501):
#    print(f'{x} {f(x)}')