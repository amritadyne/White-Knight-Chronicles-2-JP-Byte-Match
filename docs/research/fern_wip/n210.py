import os,sys,itertools; sys.path.insert(0,os.environ['S'])
from kp import *; import lh
O=['-O2']; a='00bb204c'; src=open(S+'/n209.py').read(); J=[]
exec('\n'.join(l for l in src.split('\n') if l.startswith(('LK=','B=','F='))))
B=B.replace('void* operator new(__SIZE_TYPE__) throw() __asm__("fn_00bb3234");','void* operator new(__SIZE_TYPE__) @H __asm__("fn_00bb3234"); struct Nt {}; void* operator new(__SIZE_TYPE__, const Nt&) throw(); extern "C" void* fn_00bb3234(__SIZE_TYPE__) @H; inline void* operator new(__SIZE_TYPE__, void* p, int) { return p; }')
NW=['p = new Li_X; fn_00bb0bc8(p);','void* q = fn_00bb3234(52); p = new (q) Li_X; fn_00bb0bc8(p);','void* q = fn_00bb3234(52); p = (Li_X*)q; if (q) new (q, 0) Li_X; fn_00bb0bc8(p);','p = (Li_X*)fn_00bb3234(52); if (p) new (p, 0) Li_X; fn_00bb0bc8(p);','p = (Li_X*)fn_00bb3234(52); new (p) Li_X; fn_00bb0bc8(p);','p = new Li_X(); fn_00bb0bc8(p);','Li_X* q = new Li_X; fn_00bb0bc8(q); p = q;']
for H in ('','throw()'):
 for n in NW:
  for th in (0,1):
   for gl in ('','int'):
    l=LK
    if th: l=l.replace('void fn_00b97664(int); void fn_00b975e8(int); void* fn_00bc00b0();','void fn_00b97664(int) throw(); void fn_00b975e8(int) throw(); void* fn_00bc00b0() throw();')
    f=F
    if gl: f=f.replace('Li_X* p = (Li_X*)fn_00bc00b0(); if (p == 0)','Li_X* p = (Li_X*)fn_00bc00b0(); if (!p)').replace('@S p->m_c = 63;','@S p->m_c = 63;')
    y=lh.H('grow',1)+(l+B+f).replace('@S',n).replace('p->m_nm @N','p->m_nm.assign("C")').replace('m_r < (u32)-1','m_r != (u32)-1').replace('@H',H).replace('_X','_'+a)
    J.append((y,(H,n,th,gl)))
sy='_Z10f_%sv'%a; R=run(a,sy,J,O); keep(a,sy,'u2',R,J)
print([(r[0],J[r[2]][1]) for r in R][::2])
i=[k for k,j in enumerate(J) if j[1][0]=='' and 'if (q)' in j[1][1] and j[1][2]==0][0]; open(S+'/t204.cpp','w').write(J[i][0])
