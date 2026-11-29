import sys
input = lambda :sys.stdin.readline().strip()

sys.setrecursionlimit(101010);

n,a,b = list(map(int,input().split()))
if(n==1):
    print(0)
else:
    print(min(n*a,n*b))