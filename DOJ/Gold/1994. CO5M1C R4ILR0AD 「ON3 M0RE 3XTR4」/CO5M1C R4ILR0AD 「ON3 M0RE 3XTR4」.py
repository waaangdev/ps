import sys
import math
from collections import deque

input = lambda :sys.stdin.readline().strip()
print = lambda *x:sys.stdout.write(' '.join(map(str,x))+"\n")

sys.setrecursionlimit(101010)

n = int(input())
li = list(map(int,input().split()))
dps = [[-1 for i in range(n+1)] for i in range(n+1)]
def dp(idx,left):
    if(dps[idx][left]!=-1): return dps[idx][left]


    rr = 0
    if(left == n-idx):
        rr= 1
    else:
        # for i in range(idx+1,n):
        dd = 2*left+idx-1
        for i in range(dd-1,dd+2):
            if(i>=n or i<=idx):continue

            d = (i-idx+1)-((i-idx+1)//2)

            if(d==left):
                d2 = li[i]-((i-idx+1)//2-1)
                if(d2 > 0):
                    rr+=dp(i,d2)
                rr %= 998244353

    
    rr %= 998244353
    dps[idx][left] = rr
    #print(idx,left,rr)
    return rr
rr = 0
for i in range(n):
    if(li[i]-i>0): rr+=dp(i,li[i]-i)
    #print(i,rr)
rr%=998244353
print(rr)