import os,sys; S=os.environ['S']; sys.path.insert(0,S); import n640,aisr; from n640 import *
A_='__attribute__((always_inline)) '
DD={'b':'  void td2() { tidy(true); }\n  ~Bs() { td2(); }','c':'  '+A_+'~Bs() { tidy(true, 0); }','d':'  '+A_+'void td2() { tidy(true); }\n  ~Bs() { td2(); }','e':'  void td2() { tidy(true); }\n  '+A_+'~Bs() { td2(); }','f':'  ~Bs() { if (m_r >= BUF) this->al.deallocate(u.p, m_r + 1); m_r = BUF - 1; eos(0); }','g':'  ~Bs() { tidy(true); m_r = BUF - 1; }'}
D=dict((n,x) for x,n in JD); J=[]
for k,x in DD.items():
  t=D['jr00'].replace('  ~Bs() { tidy(true); }',x)
  assert x in t
  for tt in (0,1):
    u=t
    if tt: u=u.replace('  void tidy(bool built = false','  inline '+'void tidy(bool built = false').replace('  void eos(','  '+A_+'void eos(').replace('  static void as(','  '+A_+'static void as(')
    for n in range(560,730,6): J.append((aisr.app(u,(), '',n),k+str(tt)+'_%d'%n))
r=shape(a,sy,J,['-O2']); g={}
for d,n,i in r:
    if d>9000: print(n[:200]); break
    nn,ln=n.split(':'); k=nn.rsplit('_',1); g.setdefault((k[0],d,ln),[]).append(int(k[1]))
for k in sorted(g,key=lambda k:k[1])[:18]: print(k,min(g[k]),max(g[k]),len(g[k]))
open(S+'/mp_%s.cpp'%a,'w').write(J[r[0][2]][0])
