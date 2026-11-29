import sys
input = lambda :sys.stdin.readline().strip()

sys.setrecursionlimit(101010);

n = int(input())
li = list(map(int,input().split()))

rr = 0

for i in range(n):
    if(li[i] == n):
        rr+=1

for i in range(n):
    for j in range(i+1,n):
        d = i+1+((j-i-1)-((j-i-1)//2))
        if(li[i] == d and li[j] == n-d):
            rr+=1
            #print(li[i], d , li[j], n-d)
print(rr)