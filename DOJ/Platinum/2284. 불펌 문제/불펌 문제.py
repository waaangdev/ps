import sys
from collections import deque
import random
import math
import heapq #minheap

input = lambda: sys.stdin.readline().rstrip()
print = lambda *a,end='\n': sys.stdout.write(' '.join(map(str,a))+end)

#n = int(input())
#li = list(map(int,input().split()))

sys.setrecursionlimit(100010)
#sys.set_int_max_str_digits(101000)

pows = [i*i for i in range(2,400)]
pl = [0 for i in range(161616)]
for i in pows:
    pl[i]=1

n =  int(input())

if(n==1):
    print(-1)
else:
    # if(round(math.sqrt(round(math.sqrt(n))))**2 == round(math.sqrt(n))):
    #     print(n,round(math.sqrt(n)))
    #     #print((str(round(math.sqrt(n)))+" ")*round(math.sqrt(n)))
    # else:
    dp = [[-1 for i in range(n+1)] for i in range(17)]
    rl = []
    def sol(i,j):
        if(dp[i][j]!=-1):return dp[i][j]
        if(j==0):
            if(i==0):
                dp[i][j]=1
            else:
                dp[i][j]=0
        else:
            if(i==0):
                dp[i][j]=0
            elif(i==1):
                if(pl[j]==1):
                    dp[i][j]=1
                    rl.append(j)
                else:
                    dp[i][j]=0
            else:
                for k in pows:
                    if(k>j):break
                    if(k!=n):
                        if(sol(i-1,j-k)==1):
                            dp[i][j] = 1
                            rl.append(k)
                            break
        #print(i,j,dp[i][j])
        return dp[i][j]
    rr = -1
    for i in pows:
        if(i<17):
            if(sol(i,n)==1):
                rr=i
                break
    #print(n,rr,rl,"!!")
    if(rr == -1):
        print(rr)
    else:
        print(rr)
        print(*rl)

