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


n= int(input())
li  = list(map(int,input().split()))
li2 = []
li3 = [0 for i in range(7)]
rr = 0
for i in li:
    if(i%7!=0):
        li2.append(i%7)
        li3[i%7]+=1
    if(i%7==4):
        rr=1

if(rr or len(li2)> 30):
    print("YES")
else:
    dp = [[0 for i in range(10**5)] for i in range(7)]
    def sol(i,j):
        if(j==4):return 1
        if(dp[j][i]==1):return 0
        dp[j][i]=1
        i2 = list((5-len(str(i)))*"0"+str(i))
        for k in range(5):
            if(i2[k]!="0"):
                i3 = i2[:]
                i3[k] = str(int(i3[k])-1)
                if(sol(int(''.join(i3)),(j+[1,2,3,5,6][k])%7)):
                    return 1
        return 0
    if(int(sol(int(''.join(map(str,[li3[1],li3[2],li3[3],li3[5],li3[6]]))),0))):
        print("YES")
    else:
        print("NO")
    
            
            
            
    
