def pall(r):
    e=len(r) -1
    s=0
    while(s<e):
        if r[e] != r[s]:
            return False
        s+=1
        e-=1
    return True

r=(1,2,3,3,2,1)

if pall(r):
    print("flip flop")
else:
    print("not a flip flop")