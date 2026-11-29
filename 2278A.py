t=int(input())
for _ in range(t):
    x,y=map(int,input().split())
    a=input()
    b=input()
    c=""
    e=list(b)
    for ch in a:
        if ch not in e:
            c+=ch
        else:
            e.remove(ch)
    if len(e)==0 and sorted(c)==sorted("six"):
        print("YES")
    else:
        print("NO")
