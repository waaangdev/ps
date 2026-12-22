N,P,Q,X,Y = list(map(int,input().split()))
sets = {}

def sol(i):
    if(i<1):return 1
    if(i in sets):
        return sets[i]
    sets[i] = sol(i//P-X)+sol(i//Q-Y)
    return sets[i]

print(sol(N))