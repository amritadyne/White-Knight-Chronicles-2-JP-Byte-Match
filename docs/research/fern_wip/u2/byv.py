import os,sys,re,bat
S=os.environ['S']; have=set(open(S+'/m_now.txt').read().split()); best={}
for l in open(S+'/best.txt'):
    x=l.split(); 
    if len(x)>2 and x[1].isdigit(): best[x[0]]=min(best.get(x[0],(999,)),(int(x[1]),x[2]))
from common import *
F=load_functions(); lo,hi=int(sys.argv[1],16),int(sys.argv[2],16); R=[]
for a in sorted(F):
    h='%08x'%a
    if not lo<=a<hi or h in have: continue
    try: t=bat.target(h)
    except Exception: continue
    if len(t)>400: continue
    out=[]
    for i,x in enumerate(t[:40]):
        if x=='bl': break
        m=re.match(r'mr (r(?:1[4-9]|2\d|3[01])),(r(?:[4-9]|10))$',x)
        if not m: continue
        r,p=m.groups(); uses=[y for k,y in enumerate(t) if k!=i and re.search(r'\b%s\b'%r,y) and not re.match(r'(std|ld) %s,'%r,y)]
        if uses and all(re.match(r'mr (r[3-9]|r10),%s$'%r,y) for y in uses): out.append((p,len(uses)))
    if out: R.append((best.get(h,(9999,''))[0],h,len(t),out))
for x in sorted(R): print(*x)
