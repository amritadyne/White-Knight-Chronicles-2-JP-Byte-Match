import sys,itertools; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); import n418; from n418 import *
b=[t for t,k in n418.J if k==('nest','and','val','a')][0]
I=IF['and']; Q='Fz@ fp = p.fp; int off = p.off;'.replace('@',x); assert I in b and Q in b
J1=[(b.replace(I,I.replace('--off;',r)),r) for r in ('off -= sizeof(E);','off -= (unsigned long)sizeof(E);','off = (long)off - 1;','{ int o = off; off = o - 1; }','off = off + -1;','off -= (long)sizeof(E);','{ off--; }')]
J1+=[(b.replace(I,I.replace('cvt == 0',r)),r) for r in ('!cvt','(int)(long)cvt == 0','(u32)(sz)cvt == 0u','cvt == (void*)0','this->nocv()')]
J1[-1]=(J1[-1][0].replace('void rback()','bool nocv() const { return cvt == 0; } void rback()'),'nocv')
c=I.split('--off')[0]
J1+=[(b.replace(I,r),r) for r in (c.replace('if (','bool q = (').rstrip()[:-1]+'); if (q) --off;','if (!(this->gptr() < this->egptr() && this->gptr() == &mc && way == 1 && cvt == 0)) ; else --off;',c+'{ --off; for (int i = 0; i < 1; ++i) ; }')]
J2=[]
for n,m,u in (('m1','Fz@ gf() const { return fp; } int go() const { return off; }','Fz@ fp = p.gf(); int off = p.go();'),('m2','Fz@ gf() const { return fp; } operator int() const { return off; }','Fz@ fp = p.gf(); int off = (int)p;'),('m3','const Fz@& gf() const { return fp; }','Fz@ fp = p.gf(); int off = p.off;'),('m4','Fz@ gf() const { return fp; } int fo() const { return 0; }','Fz@ fp = p.gf(); int off = p.off - p.fo();'),('m5','Fz@ gf() const { return fp; } int go() const { return off; }','int off = p.go(); Fz@ fp = p.gf();'),('m6','Fz@ gf() { return fp; }','Fz@ fp(p.gf()); int off(p.off);'),('m7','','Fz@ fp; fp = p.fp; int off = p.off;'),('m8','','Fz@ fp; int off = p.off; fp.a = p.fp.a; fp.s = p.fp.s;'),('m9','','const Ps@& q = p; Fz@ fp = q.fp; int off = q.off;'),('m10','','int off = p.off; Fz@ fp; fp = *&p.fp;')):
  J2.append((b.replace(Q,u.replace('@',x)).replace('struct Ps@ { int off;'.replace('@',x),('struct Ps@ { int off; '+m).replace('@',x)),n))
  J2.append((J2[-1][0].replace('Ps%s p, int) {'%x,'Ps%s p, int) { bool ok = true; '%x),n+'k'))
if __name__=='__main__':
  for a,s,J in (('01026c7c','_ZN11Fb_01026c7cIcE7seekposE11Ps_01026c7ci',J2),('01026e74','_ZN11Fb_01026c7cIcE7seekoffEiii',J1)):
    R=run(a,s,J,['-O2']); print(a,[(q[0],J[q[2]][1],q[1][:200] if q[0]>9000 else '') for q in R]); open(S+'/w48_%s.cpp'%a,'w').write(J[R[0][2]][0])
