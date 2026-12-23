"""dead.py FILE ADDR VARS [SKIPTEXT]: insert one or two unused copies at every statement start of the hand file's function body, score."""
import sys; from h69 import *; import re
f,a,vs=sys.argv[1],int(sys.argv[2],16),sys.argv[3].split(','); b=open(f).read()
st=b.index(sys.argv[4]) if len(sys.argv)>4 else 0
pos=[m.end() for m in re.finditer(r'[;{}] (?=[A-Za-z(_])',b) if m.start()>st]
T={}
for i,p in enumerate(pos):
    for v in vs:
        if v[0]=='-': 
            continue
        T[f'{i}{v}']=b[:p]+f'int d_{i} = {v}; '+b[p:]
def rk(T): 
    r=[]; K=list(T)
    for i in range(0,len(K),240): r+=E3(a,{k:T[k] for k in K[i:i+240]})
    return sorted(r)
r=rk(T); print(len(T),[(x[0],x[1]) for x in r[:8]])
top=[x[1] for x in r if x[0]<=r[0][0]+int(sys.argv[5] if len(sys.argv)>5 else 30)][:40]
U={}
for x,y in itertools.combinations(top,2):
    i,j=int(re.match(r'\d+',x)[0]),int(re.match(r'\d+',y)[0])
    if i==j: continue
    if i>j: i,j,x,y=j,i,y,x
    vx,vy=x[len(str(i)):],y[len(str(j)):]
    t=b[:pos[i]]+f'int d_{i} = {vx}; '+b[pos[i]:pos[j]]+f'int d_{j} = {vy}; '+b[pos[j]:]
    U[f'{x}+{y}']=t
r2=rk(U) if U else []; print(len(U),[(x[0],x[1]) for x in r2[:8]])
q=min(r[:1]+r2[:1]); W={**T,**U}; open('build/try/ke/dead.cpp','w').write(W[q[1]])
