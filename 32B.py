a=input()
res=""
s=0
for i in range(len(a)): 
    if s:
        s=0
        continue
    if a[i]==".":
        res+="0"
    elif a[i]=="-" and a[i+1]==".":
        s=1
        res+="1"
    elif a[i]=="-" and a[i+1]=="-":
        s=1
        res+="2"
print(res)

