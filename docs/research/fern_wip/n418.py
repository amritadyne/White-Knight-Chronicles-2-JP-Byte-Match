import sys,itertools; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); import n410b,n417; from n417 import *
b=BA['sb']; J=[]
FZ={'flat':'struct Fz@ { u32 a, b; u16 c, d; };','nest':'struct Fz@ { int a; Mb@ s; };','nest2':'struct Mc@ { u32 w; u16 a, b; }; struct Fz@ { int a; Mc@ s; };','nctor':'struct Fz@ { int a; Mb@ s; Fz@() {} };'}
X={'int':'struct Ps@ { int off;','lg':'struct Ps@ { int off;'}
PO={'param':('Fz@ fp = p.fp; int off = p.off;','int off = p.off; Fz@ fp = p.fp;'),'meth':('Fz@ fp = p.fp; int off = p.off;','Fz@ fp = p.gf(); int off = (int)p - 0;')}
IF={'and':'if (this->gptr() < this->egptr() && this->gptr() == &mc && way == 1 && cvt == 0) --off;','nest':'if (this->gptr() < this->egptr() && this->gptr() == &mc && way == 1) { if (cvt == 0) --off; }','sz':'if (this->gptr() < this->egptr() && this->gptr() == &mc && way == 1 && cvt == 0) off -= (int)sizeof(E);','L':'if (this->gptr() < this->egptr() && this->gptr() == &mc && way == 1 && cvt == 0) { --off; for (int i = 0; i < 2; ++i) ; }','amp':'if (&mc == this->gptr() && this->gptr() < this->egptr() && way == 1 && cvt == 0) off = off - 1;'}
i0=IF['and'] if IF['and'] in b else None; print(i0 is not None)
C='Ps@(int o) : off(o), fp(g_01552a78), st(g_0157f470) {} Ps@(Mb@ s, Fz@ f) : off(0), fp(f), st(s) {}'
CT={'val':C,'ref2':C.replace('Mb@ s, Fz@ f','const Mb@& s, const Fz@& f'),'mix':C.replace('Mb@ s, Fz@ f','Mb@ s, const Fz@& f')}
for f,i,c,p in itertools.product(FZ,IF,CT,('a','b')):
  t=b.replace(FZ['flat'].replace('@',x),FZ[f].replace('@',x)).replace(IF['and'],IF[i]).replace(C.replace('@',x),CT[c].replace('@',x))
  if p=='b': t=t.replace(*[q.replace('@',x) for q in PO['param']])
  J.append((t,(f,i,c,p)))
if __name__=='__main__':
  for a,s in (('01026c7c','_ZN11Fb_01026c7cIcE7seekposE11Ps_01026c7ci'),('01026e74','_ZN11Fb_01026c7cIcE7seekoffEiii')):
    R=run(a,s,J,['-O2']); print(a,[(q[0],J[q[2]][1],q[1][:200] if q[0]>9000 else '') for q in R][:12]); open(S+'/w47_%s.cpp'%a,'w').write(J[R[0][2]][0])
