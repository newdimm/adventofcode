#!/bin/python3
import sys
 
fname = "test.txt"
debug = False
 
if __name__ == "__main__":
    if len(sys.argv) > 1:
        fname = sys.argv[1]
        if len(sys.argv) > 2 and sys.argv[2] == "debug":
            debug = True

d = {}

with open(fname, "rt") as f:
    for line in f:
        line = line.strip()
        n = int(line)

        count = 1
        if n in d:
            count = d[n]
        else:
            count = 0

        count += 1
        d[n] = count

top = [(len(d),0), (len(d),0), (len(d),0)]
for n,count in d.items():
    for i in range(len(top)):
        if top[i][0] > count:
            nc, nn = top[i]
            top[i] = (count, n)
            count, n = nc, nn
print(top)


result = 1
for i in range(len(top)):
    result *= top[i][1]

print(result)

