import sys
import math
from collections import deque

input = lambda :sys.stdin.readline().strip()
print = lambda *x,end="\n":sys.stdout.write(' '.join(map(str,x))+end)

sys.setrecursionlimit(101010)

n = int(input())
rr=0
# for k in range(1,n+1):
#     q = n//k
#     r = n%k
#     print(q,r,k,end="")
#     if(math.gcd(q,r)==1 and q<r and r%2==0):
#         print("**")
#         rr+=1
#     else:
#         print()
# print(rr)
rr=0

for k in range(1,int(math.sqrt(n))+1):
    q = n//k
    r = n%k
    #print(q,r)
    if(math.gcd(q,r)==1 and q<r and r%2==0):
        rr+=1
li = []
#print(rr)
his = int(math.sqrt(n))
for k in range(int(math.sqrt(n)),0,-1):
    d = (n//k)-his
    his = n//k

    rr2=0
    a = n%(n//k)

    if(d>0 and (math.gcd(a,k)==1)):

        if(a%2==0):
            if(k%2==0):
                rr2+=d

                if(a==0):
                    rr2-=2
                elif(a <= k):
                    rr2-=1


            else:
                rr2+=d//2+d%2

                if(a==0):
                    rr2-=1
                elif(a <= k):
                    rr2-=1
        else:
            if(k%2==1):
                rr2+=d//2
                if(a==0):
                    rr2-=1

        #li.append([k,d,rr2,a])
        rr+=rr2
    

#print(li)
print(rr)