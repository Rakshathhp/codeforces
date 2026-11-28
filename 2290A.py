t=int(input())
for _ in range(t):
    a=list(map(int,input().split()))
    maxi=max(a)
    mini=min(a)
    maxi-=1
    mini+=1
    middle=0
    for i in a:
        if i!=max(a) and i!=min(a):
            middle=i
    if mini==maxi==middle:
        print("YES")
    else:
        print("NO")