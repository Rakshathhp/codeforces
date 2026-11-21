t=int(input())
for _ in range(t):
    n=int(input())
    a=input()
    manual=0
    initial='R'
    for ch in a:
        if ch!=initial:
            manual+=1
        if ch=='R':
            initial='B'
        else:
            initial='R'
    print(manual)