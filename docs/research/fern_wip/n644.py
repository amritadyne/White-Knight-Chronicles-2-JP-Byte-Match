import os,sys; S=os.environ['S']; sys.path.insert(0,S); import n640,aisr; from n640 import *
A_='__attribute__((always_inline)) '
EX=['0;','(void)m_n;','u32 k_ = m_r; k_++;','if (0) tidy(true);','u32 k_ = m_n; k_ = k_ * 3 + 1;','u.p = u.p;','m_r = m_r;','m_n = m_n;','if (0) m_r = 0;','{ Al<E> z_; }','this->al = this->al;','m_n = 0;','u.p = 0;']
D=dict((n,x) for x,n in JD); J=[]
for k,x in enumerate(EX):
  for w in (0,1):
    t=D['jr00'].replace('  ~Bs() { tidy(true); }','  ~Bs() { %s }'%(('tidy(true); '+x) if w==0 else (x+' tidy(true);')))
    for n in range(614,662,4): J.append((aisr.app(t,(), '',n),x+str(w)+'_%d'%n))
r=shape(a,sy,J,['-O2']); g={}
for d,n,i in r:
    if d>9000: print(n[:200]); break
    nn,ln=n.rsplit(':',1); k=nn.rsplit('_',1); g.setdefault((k[0],d,ln),[]).append(int(k[1]))
for k in sorted(g,key=lambda k:k[1])[:12]: print(k,min(g[k]),max(g[k]),len(g[k]))
open(S+'/mp_%s.cpp'%a,'w').write(J[r[0][2]][0])
