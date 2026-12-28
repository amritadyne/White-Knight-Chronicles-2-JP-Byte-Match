import sys,os; sys.path.insert(0,'tools')
from bls import *
S=os.environ['S']; M=set(open(S+'/m_now.txt').read().split()); W=set(os.listdir(S+'/qout')); W={w[-12:-4] for w in W}
R=[]
for a in F:
    h='%08x'%a
    if h in M or h in W: continue
    L=bls(h); n=L.count(h)
    if n: d=o.read(a,F[a]); R.append((h,F[a],n,'T' if b'\x88\x04' in d[:200] or b'\x89\x24' in d[:200] else ''))
open(S+'/selfrec.txt','w').write('\n'.join('%s %d %d %s'%r for r in R)); print(len(R),sum(r[1] for r in R)); print(' '.join('%s:%d:%d%s'%r for r in R))
