import sys,itertools; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); import n410b; from n410b import *
x='_01026c7c'; b=full(x,'char','fn_010264c0'); J=[]
# methods of the base; other ways to build the returned position
C0='Ps@(int o) : off(o), fp(g_01552a78), st(g_0157f470) {} Ps@(Mb@ s, Fz@ f) : off(0), fp(f), st(s) {}'.replace('@',x); assert C0 in b
CT={'val':C0,'ref':C0.replace('Mb%s s, Fz%s f'%(x,x),'const Mb%s& s, const Fz%s& f'%(x,x)),'body':'Ps@(int o) { off = o; fp = g_01552a78; st = g_0157f470; } Ps@(Mb@ s, Fz@ f) { off = 0; fp = f; st = s; }'.replace('@',x),
 'refl':'Ps@(const int& o) : off(o), fp(g_01552a78), st(g_0157f470) {} Ps@(const Mb@& s, const Fz@& f) : off(0), fp(f), st(s) {}'.replace('@',x),'def':'Ps@(int o = 0) : off(o), fp(g_01552a78), st(g_0157f470) {} Ps@(Mb@ s, Fz@ f) : off(0), fp(f), st(s) {}'.replace('@',x),
 'long':C0.replace('(int o)','(long o)')}
BA={'fb':b,'sb':b.replace('E* gptr() const { return *this->ign; } E* egptr() const { return *this->igc; }','').replace('void setp(E*','E* gptr() const { return *ign; } E* egptr() const { return *igc; } void setp(E*').replace('gptr()','this->gptr()').replace('E* this->gptr()','E* gptr()').replace('E* ethis->gptr()','E* egptr()').replace('ethis->gptr()','this->egptr()')}
CV={'eq0':'cvt == 0','not':'!cvt'}
for c in CT:
  for q in BA:
    for bad in ('plain','ps','cmp'):
      t=BA[q].replace(C0,CT[c])
      if bad=='ps': t=t.replace('return Ps%s(g_011bf480);'%x,'return (Ps%s)g_011bf480;'%x)
      if bad=='cmp': t=t.replace('gptr() == &mc','&mc == gptr()').replace('this->&mc','&mc').replace('&mc == this->gptr()','&mc == this->gptr()')
      J.append((t,(c,q,bad)))
if __name__=='__main__':
  for a,s in (('01026c7c','_ZN11Fb_01026c7cIcE7seekposE11Ps_01026c7ci'),('01026e74','_ZN11Fb_01026c7cIcE7seekoffEiii')):
    R=run(a,s,J,['-O2']); print(a,[(q[0],J[q[2]][1],q[1][:200] if q[0]>9000 else '') for q in R][:14]); open(S+'/w47_%s.cpp'%a,'w').write(J[R[0][2]][0])
