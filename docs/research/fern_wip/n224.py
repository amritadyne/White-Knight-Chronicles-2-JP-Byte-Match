import os,sys; S=os.environ['S']; sys.argv=['x','none']
s=open(S+'/n220.py').read(); s=s[:s.index("V=[]\nTH=")].replace("go3('00bb71ec'","0 and go3('00bb71ec'"); exec(s)
def go4(a,sy,bodies,sub=()):
  J=[]
  for ai in (0,1):
   for td in (1,):
     for k,b in enumerate(bodies):
      h=loc.base(0,ai,'grow').replace('@D',D)
      if td: h='#define GS_TIDY_DTOR\n'+h
      for u,v in sub: assert u in h,u; h=h.replace(u,v)
      b,_,g=b.partition('//@'); J.append(((g+h+b+'\n').replace('_X','_'+a),(ai,k)))
  sy=sy.replace('X',a); R=run(a,sy,J,O); keep(a,sy,'u2',R,J); print(a,sorted([(r[0],J[r[2]][1]) for r in R],key=lambda x:x[1]))
E=['struct ex_X { ex_X() throw() {} ex_X(const ex_X&) throw() {} virtual ~ex_X() throw(); virtual const char* what() const throw(); };',
'struct ex_X { virtual ~ex_X() throw(); virtual const char* what() const throw(); };',
'struct ex_X { ex_X() {} virtual ~ex_X() throw(); virtual const char* what() const throw(); };',
'struct ex_X { ex_X(const char* = 0) throw() {} virtual ~ex_X() throw(); virtual const char* what() const throw(); };']
R_=['struct re_X : ex_X { Ss s; explicit re_X(const Ss& m) : s(m, Ss::Asn()) {} virtual ~re_X() throw(); virtual const char* what() const throw(); };','struct re_X : ex_X { Ss s; explicit re_X(const Ss& m) { s.assign(m, 0, (u32)-1); } virtual ~re_X() throw(); virtual const char* what() const throw(); };','struct re_X : ex_X { Ss s; explicit re_X(Ss m) : s(m, Ss::Asn()) {} virtual ~re_X() throw(); virtual const char* what() const throw(); };',
'struct re_X : ex_X { Ss s; explicit re_X(const Ss& m) : s(m) {} re_X(const re_X& o) : ex_X(o), s(o.s) {} virtual ~re_X() throw(); virtual const char* what() const throw(); };',
'struct re_X : ex_X { Ss s; explicit re_X(const Ss& m) : ex_X(), s(m, Ss::Inl()) {} virtual ~re_X() throw(); virtual const char* what() const throw(); };',
'struct r0_X : ex_X { Ss s; explicit r0_X(const Ss& m) : s(m) {} virtual ~r0_X() throw(); virtual const char* what() const throw(); }; struct re_X : r0_X { explicit re_X(const Ss& m) : r0_X(m) {} virtual ~re_X() throw(); virtual const char* what() const throw(); };']
V=[]
A_='inline __attribute__((always_inline)) '; N_='__attribute__((noinline)) '
for g in ('','#define GS_AS '+A_+'\n'):
 for x in ('',A_):
  for r in ('explicit @re_X(const Ss& m) : s(m, Ss::Asn()) {}','explicit @re_X(const Ss& m) { s.assign(m, 0, (u32)-1); }','explicit @re_X(const Ss& m) : s() { s = m; }'):
   for b in (0,1):
    e=E[0]; e=e.replace('ex_X() throw() {}',A_+'ex_X() throw() {}') if b else e
    V.append(CM+F+e+'\nstruct re_X : ex_X { Ss s; '+r.replace('@',x)+' virtual ~re_X() throw(); virtual const char* what() const throw(); };\nLc_X::Lc_X(const char* q, int c) : p(new Li_X) { try { Li_X::init(); Lf_X i(c, q); if (cq_X(i.name(), "*") == 0) throw re_X("bad locale name"); fn_00bb75f4(i, c, p, 0); } catch (...) { delete p->dec(); throw; } }//@'+g)
go4('00bb8614','_ZN11Lc_XC1EPKci',V,sub=[('Lc_X(const Lc_X& o);','Lc_X(const char* q, int c);')])
