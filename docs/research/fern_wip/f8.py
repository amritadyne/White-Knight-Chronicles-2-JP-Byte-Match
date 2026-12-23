import f7; from f7 import *; import fam
o=dict(F); F.clear()
Z=lambda s:s.replace('stub_C(); virtual','stub_C(); int zz; virtual')
for x in ('00b54d58','00b54ec0','00b54bd0','00b4b27c'):
    F[x]=[(l+w,Z(s) if not w else Z(s).replace('virtual ~L1() {} };','virtual ~L1() {} };\nstruct L0_ : L1 { L0_(int y, int z) : L1(y, z) {} virtual ~L0_() {} };').replace('T : L1','T : L0_').replace(': L1(y, z), ',': L0_(y, z), ')) for l,s in o[x] if l[0] in 'a' for w in ('','w')]
for x in ('00aece1c','00aed0c8'):
    F[x]=[]
    b0=o[x][0][1]
    body=b0[b0.index('Op f(T* t)'):b0.index('\n// as')]
    for k,b in enumerate(('Op& h = t->h; if (!h.g()) h = Op(gg->mk(s1, s2)); return h;','Op& h = t->h; if (!h) h = Op(gg->mk(s1, s2)); return h;','Op& h = t->h; Rx* p = h.p; if (!p) { h = Op(gg->mk(s1, s2)); p = h.p; } return Op(p);','Op& h = t->h; if (!h.g()) { h = Op(gg->mk(s1, s2)); } return Op(h.g());','Op& h = t->h; if (h.p) return h; h = Op(gg->mk(s1, s2)); return h;')):
      for r,(a,c) in enumerate((('Op() : p(0) {}','Op() : p(0) {} Rx* g() const { return p; } bool operator!() const { return p == 0; }'),('Op() : p(0) {}','Op() : p(0) {} Rx* g() const { return (Rx*)(u32)p; } bool operator!() const { return !(bool)p; }'))):
       for q in (0,1,2):
        s=b0.replace(body,'Op f(T* t) { '+b+' }').replace(a,c)
        if q==1: s=s.replace('Op(const Op& o) : p(o.p) { if (p)','Op(const Op& o) : p(o.g()) { if (p != 0)')
        if q==2: s=s.replace('Op(const Op& o) : p(o.p) { if (p) fn_00b2df78(p); }','Op(const Op& o) : p(0) { p = o.p; if (o.p) fn_00b2df78(o.p); }')
        F[x].append('%d%d%d'%(k,r,q) and ('%d%d%d'%(k,r,q),s))
for x in ('00b24904','00b24d64'):
  F[x]=[]
  for v in '1235':
    for k,(n1,n2) in enumerate(((1,0),(0,1),(1,1),(0,2))):
      pre=''.join('struct M%d : %s { virtual ~M%d() {} };\n'%(i,'stub_C' if i==0 else 'M%d'%(i-1),i) for i in range(n1))
      b='M%d'%(n1-1) if n1 else 'stub_C'
      s=Z(PB+VB[v])+pre+'struct L1 : '+b+' { Bf n; L1(const char* s) : n(s) {} virtual ~L1() {} };\n'
      p='L1'
      for i in range(n2): s+='struct N%d : %s { N%d(const char* s) : %s(s) {} virtual ~N%d() {} };\n'%(i,p,i,p,i); p='N%d'%i
      for h,(e,i) in enumerate((('',''),('bool b; ',', b(z)'))):
        if h: t='struct T : '+p+' { bool b; Ar<Op> c; T(const char* s, bool z); virtual ~T(); };\nT::T(const char* s, bool z) : '+p+'(s), b(z) {}'
        else: t='struct N9 : '+p+' { bool b; N9(const char* s, bool z) : '+p+'(s), b(z) {} virtual ~N9() {} };\nstruct T : N9 { Ar<Op> c; T(const char* s, bool z); virtual ~T(); };\nT::T(const char* s, bool z) : N9(s, z) {}'
        F[x].append((v+str(k)+str(h),W+s+t+'\n// as ._ZN1TC1EPKcb '+x+'\n'))
if __name__=='__main__': main()
