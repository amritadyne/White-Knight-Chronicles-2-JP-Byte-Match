from hv1 import *; from pm import PM as A; import itertools
w=sys.argv[1]
A+='''struct Tf4 { W c0, c1, c2, c3; inline W& col(int i) { return (&c0)[i]; } inline const W& col(int i) const { return (&c0)[i]; } };
struct Aa { W a, b; };
static inline void mls(W& o, const W& a, const W& s, int i);
'''
if w=='box':
  s=A+'''static inline void abs_(W& o, const W& a) { o.q = vec_andc(a.q, (V4)sg); }
static inline void setall(W& o, float f) { o.q = sp(f); }
TPD
HLP
struct BS { u32 z[4]; float m_16; u32 y[3]; W m_32, m_48; void g(const Tf4& t, float r, Aa& o) const; };
void BS::g(const Tf4& t, float r, Aa& o) const { BODY }
// as ._ZNK2BS1gERK3Tf4fR2Aa 00d8e9e8
'''
  init('00d8e9e8',s.replace('BODY','').replace('HLP','').replace('TPD','')); J=[]
  TP=['inline void tp(W& o, const Tf4& t, const W& v) { V4 r = vec_madd(vec_splat(v.q, 0), t.%s.q, t.%s.q); r = vec_madd(vec_splat(v.q, 1), t.%s.q, r); r = vec_madd(vec_splat(v.q, 2), t.%s.q, r); o.q = r; }',
      'inline void tp(W& o, const Tf4& t, const W& v) { const V4 b = v.q; V4 r = vec_madd(vec_splat(b, 0), t.%s.q, t.%s.q); r = vec_madd(vec_splat(b, 1), t.%s.q, r); r = vec_madd(vec_splat(b, 2), t.%s.q, r); o.q = r; }']
  Cl=[('c0','c3','c1','c2'),('col(0)','col(3)','col(1)','col(2)'),('c0','col(3)','col(1)','col(2)')]
  H=['muls(x, t.%s, vec_splat(h.q, 0)); muls(y, t.%s, vec_splat(h.q, 1)); muls(z, t.%s, vec_splat(h.q, 2)); ','x.q = vec_madd(vec_splat(h.q, 0), t.%s.q, ZERO()); y.q = vec_madd(vec_splat(h.q, 1), t.%s.q, ZERO()); z.q = vec_madd(vec_splat(h.q, 2), t.%s.q, ZERO()); ']
  AB=['abs_(x, x); abs_(y, y); abs_(z, z); ','abs_(z, z); abs_(x, x); abs_(y, y); ']
  R=[('','W rr; setall(rr, r); '),('W rr; setall(rr, r); ','')]
  SM=['x.add(x, y); z.add(z, rr); W e; e.add(x, z); ','x.add(x, y); z.add(z, rr); x.add(x, z); W& e = x; ','W e; e.add(x, y); z.add(z, rr); e.add(e, z); ','W e; e.add(z, rr); x.add(x, y); e.add(x, e); ']
  F=['W m; tp(m, t, c); W n; n.sub(zv(), e); o.b.add(e, m); o.a.add(n, m); ','W n; n.sub(zv(), e); W m; tp(m, t, c); o.b.add(e, m); o.a.add(n, m); ','o.a.sub(zv(), e); o.b = e; W m; tp(m, t, c); o.a.add(o.a, m); o.b.add(o.b, m); ','W m; tp(m, t, c); W n; n.sub(zv(), e); o.a.add(n, m); o.b.add(e, m); ']
  for (a,tp),(b,c),(d,h),(e,ab),(f,r),(g,sm),(i,ff) in itertools.product(enumerate(TP),enumerate(Cl),enumerate(H),enumerate(AB),enumerate(R),enumerate(SM),enumerate(F)):
    body='W x, y, z; '+r[0]+h%(c[0],c[2],c[3])+ab+r[1]+sm+ff
    J.append((s.replace('TPD','static inline W zv() { W z; z.zero(); return z; }\nstatic '+tp%c).replace('HLP','static inline void ob(Aa& o, const Tf4& t, const W& h, const W& c, float r) { '+body+'}').replace('BODY','ob(o, t, m_32, m_48, r + m_16);'),(a,b,d,e,f,g,i)))
if w=='tv':
  s=open(S+'/best/00d8bec8.cpp').read(); init('00d8bec8',s)
  J=[(s,'0')]
if w=='ls':
  s=A+'''struct Tr; extern const Tr idv __asm__("lbl_015571c0"); struct Sh { virtual ~Sh(); virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5();virtual void ga(const Tr& t, float f, Aa& o) const; }; struct Ci { const Sh* m_0; u32 a[3]; }; struct LS { u32 z[6]; Ar<Ci> m_24; u32 y[3]; W m_48, m_64; void ra(Aa& o); };
static inline V4 mn(const W& a, const W& b) { return vec_min(a.q, b.q); }
void LS::ra(Aa& o) { m_24[0].m_0->ga(idv, 0.0f, o); BODY }
// as ._ZN2LS2raER2Aa 00d86e08
'''
  init('00d86e08',s.replace('BODY','')); J=[]
  T=['W c; c.add(o.a, o.b); muls(m_64, c, half_()); W d; d.sub(o.b, o.a); muls(m_48, d, half_()); ','m_64.add(o.a, o.b); muls(m_64, m_64, half_()); m_48.sub(o.b, o.a); muls(m_48, m_48, half_()); ','cen(m_64, o); hal(m_48, o); ','W c, d; c.add(o.a, o.b); c.q = vec_madd(half_(), c.q, ZERO()); m_64 = c; d.sub(o.b, o.a); d.q = vec_madd(half_(), d.q, ZERO()); m_48 = d; ','m_64.q = vec_madd(half_(), vec_add(o.a.q, o.b.q), ZERO()); m_48.q = vec_madd(half_(), vec_sub(o.b.q, o.a.q), ZERO()); ','W c; c.add(o.a, o.b); mulk(m_64, half_(), c); W d; d.sub(o.b, o.a); mulk(m_48, half_(), d); ']
  L=['for (int i = 1; i < m_24.size(); i++) { Aa a; m_24[i].m_0->ga(idv, 0.0f, a); MM }']
  MM=['o.a.mi(o.a, a.a); o.b.ma(o.b, a.b); ','o.a.mi(a.a, o.a); o.b.ma(a.b, o.b); ','o.a.mi(o.a, a.a); o.b.ma(a.b, o.b); ','o.a.mi(a.a, o.a); o.b.ma(o.b, a.b); ']
  LD=['','extern const V4 xx_; ']
  h=s.replace('inline void zero()','inline void mi(const W& a, const W& b) { q = vec_min(a.q, b.q); } inline void ma(const W& a, const W& b) { q = vec_max(a.q, b.q); } inline void zero()').replace('static inline V4 mn(','static inline void mulk(W& o, V4 k, const W& a) { o.q = vec_madd(k, a.q, ZERO()); } static inline void cen(W& o, const Aa& b) { o.add(b.a, b.b); mulk(o, half_(), o); } static inline void hal(W& o, const Aa& b) { o.sub(b.b, b.a); mulk(o, half_(), o); }\nstatic inline V4 mn(')
  for (a,t),(b,m) in itertools.product(enumerate(T),enumerate(MM)):
    for c in range(3):
      x=h if c==0 else h.replace('const V4 z = {0.5f,0.5f,0.5f,0.5f}; return z;','static const V4 z = {0.5f,0.5f,0.5f,0.5f}; return z;') if c==1 else h.replace('static inline V4 half_() { const V4 z = {0.5f,0.5f,0.5f,0.5f}; return z; }','extern const V4 hh_; static inline V4 half_() { return hh_; }')
      J.append((x.replace('BODY',L[0].replace('MM',m)+' '+t),(a,b,c)))
print(len(J)); ev(J,out='hp/ks_'+w,top=5); raw(open(S+'/hp/ks_%s.cpp'%w).read(),n=0,m=45)
