# nnd.py: for each lead of nnm.txt, the number of differing lines with register numbers hidden
import os,re,bat,difflib
from multiprocessing import Pool
S=os.environ['S']
n=lambda I:[re.sub(r'\b([rf])\d+\b',r'\1',x) for x in I]
def g(l):
    p=l.split(); out=[]
    try:
        A=n(bat.target(p[1]))
        for q in p[3:5]:
            b=q.split(':')[0]; B=n(bat.target(b)); d=sum(1 for x in list(difflib.unified_diff(B,A,n=0,lineterm=''))[2:] if x[0] in '+-'); out.append((d,b))
    except Exception: return None
    return (min(out)[0],p[1],p[2],min(out)[1],len(A)) if out else None
if __name__=='__main__':
    L=[l for l in open(S+'/nnm.txt') if float(l.split()[0])>=0.12]
    with Pool(3) as P: R=[r for r in P.imap_unordered(g,L,8) if r]
    R.sort(key=lambda r:r[0]/(r[4]+10)); open(S+'/nnd.txt','w').write(''.join('%d %s %s %s %d\n'%r for r in R))
