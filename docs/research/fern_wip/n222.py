import os,sys; S=os.environ['S']; sys.argv=['x','none']
s=open(S+'/n220.py').read(); s=s[:s.index("V=[]\nTH=")].replace("go3('00bb71ec'","0 and go3('00bb71ec'"); exec(s)
def go4(a,sy,bodies,sub=()):
  J=[]
  for td in (1,):
     for k,b in enumerate(bodies):
      h=loc.base(0,0,'grow').replace('@D',D)
      if td: h='#define GS_TIDY_DTOR\n'+h
      for u,v in sub: assert u in h,u; h=h.replace(u,v)
      J.append(((h+b+'\n').replace('_X','_'+a),(td,k)))
  sy=sy.replace('X',a); R=run(a,sy,J,O); keep(a,sy,'u2',R,J); print(a,[(r[0],J[r[2]][1]) for r in R][:12])
E=['struct ex_X { ex_X() throw() {} ex_X(const ex_X&) throw() {} virtual ~ex_X() throw(); virtual const char* what() const throw(); };',
'struct ex_X { virtual ~ex_X() throw(); virtual const char* what() const throw(); };',
'struct ex_X { ex_X() {} virtual ~ex_X() throw(); virtual const char* what() const throw(); };',
'struct ex_X { ex_X(const char* = 0) throw() {} virtual ~ex_X() throw(); virtual const char* what() const throw(); };']
R_=['struct re_X : ex_X { Ss s; explicit re_X(const Ss& m) : s(m, Ss::Asn()) {} virtual ~re_X() throw(); virtual const char* what() const throw(); };','struct re_X : ex_X { Ss s; explicit re_X(const Ss& m) { s.assign(m, 0, (u32)-1); } virtual ~re_X() throw(); virtual const char* what() const throw(); };','struct re_X : ex_X { Ss s; explicit re_X(Ss m) : s(m, Ss::Asn()) {} virtual ~re_X() throw(); virtual const char* what() const throw(); };',
'struct re_X : ex_X { Ss s; explicit re_X(const Ss& m) : s(m) {} re_X(const re_X& o) : ex_X(o), s(o.s) {} virtual ~re_X() throw(); virtual const char* what() const throw(); };',
'struct re_X : ex_X { Ss s; explicit re_X(const Ss& m) : ex_X(), s(m, Ss::Inl()) {} virtual ~re_X() throw(); virtual const char* what() const throw(); };',
'struct r0_X : ex_X { Ss s; explicit r0_X(const Ss& m) : s(m) {} virtual ~r0_X() throw(); virtual const char* what() const throw(); }; struct re_X : r0_X { explicit re_X(const Ss& m) : r0_X(m) {} virtual ~re_X() throw(); virtual const char* what() const throw(); };']
V=[]
for e in E:
 for r in R_:
  for t in ('throw re_X("bad locale name");','throw re_X(Ss("bad locale name"));','{ Ss m("bad locale name"); throw re_X(m); }'):
   V.append(CM+F+e+'\n'+r+'\nLc_X::Lc_X(const char* q, int c) : p(new Li_X) { try { Li_X::init(); Lf_X i(c, q); if (cq_X(i.name(), "*") == 0) '+t+' fn_00bb75f4(i, c, p, 0); } catch (...) { delete p->dec(); throw; } }')
go4('00bb8614','_ZN11Lc_XC1EPKci',V,sub=[('Lc_X(const Lc_X& o);','Lc_X(const char* q, int c);')])
