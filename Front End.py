n=int(input())
m=list(map(int,input().split()))
for i in range(n):
    if len(m)!=1 and len(m)!=0:
        print(m[0],m[-1],end=" ")
        m.pop(0)
        m.pop(-1)
    elif len(m)==0:
        break    
    else:
        print(m[0])
        m.pop(0)
