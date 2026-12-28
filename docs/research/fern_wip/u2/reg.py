# reg.py LO HI MIN MAX: open functions ranked by how repetitive their instructions are
import sys,os,re,zlib,bat; from common import *
S=os.environ['S']; have=set(open(S+'/m_now.txt').read().split())
F=load_functions(); lo,hi=int(sys.argv[1],16),int(sys.argv[2],16); mn,mx=int(sys.argv[3]),int(sys.argv[4]); R=[]
for a in sorted(F):
    h='%08x'%a
    if not lo<=a<hi or h in have: continue
    try: t=bat.target(h)
    except Exception: continue
    n=len(t)*4
    if not mn<=n<=mx: continue
    u=re.sub(r'\b[rf]\d+\b','R','\n'.join(t)); u=re.sub(r'-?\d+','N',u); br=sum(1 for x in t if re.match(r'b(?!l$|ctrl|lr)',x)); bl=sum(x in('bl','bctrl') for x in t)
    R.append((len(zlib.compress(u.encode()))/len(t),h,n,br,bl))
R.sort()
for r in R[:int(sys.argv[5])]: print('%.2f %s %d br%d bl%d'%r)
