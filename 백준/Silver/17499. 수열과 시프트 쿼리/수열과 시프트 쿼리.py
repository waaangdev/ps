import sys
import math
n,m = list(map(int,input().split()))
li=list(map(int,input().split()))
d = 0
for i in range(m):
    q = list(map(int,input().split()))
    if(q[0]==1):li[(d+q[1]-1)%n]+=q[2]
    elif(q[0]==3):d+=q[1]
    elif(q[0]==2):d+=(n-1)*q[1]
print(*[li[(d+i)%n] for i in range(n)])