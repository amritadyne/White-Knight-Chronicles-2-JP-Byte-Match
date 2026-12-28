from hv1 import *; from pm import PM2 as A; import itertools
w=sys.argv[1]; J=[]; F2=re.search(r'static inline void ob\(.*?\}\n',open(S+'/hp/ks_box.cpp').read())[0]
if w in 'ab':
  a=dict(a='00d81e54',b='00de1270')[w]
  s=A+F2+'''struct BS { u32 z[36]; W m_144, m_160; void g(const Tf4& t, float r, Aa& o) const; };
void BS::g(const Tf4& t, float r, Aa& o) const { BODY }
// as ._ZNK2BS1gERK3Tf4fR2Aa '''+a+'\n'
  if w=='b': s=s.replace('u32 z[36]; W m_144, m_160','u32 z[%d]; W m_144, m_160'%36)
  init(a,s.replace('BODY',''))
  f3=[F2,F2.replace('W m; tp(m, t, c); ','').replace('W rr;','W m; tp(m, t, c); W rr;')]
  for i,b in enumerate(['ob(o, t, m_144, m_160, r);','const W& h = m_144; const W& c = m_160; ob(o, t, h, c, r);']):
    for j,f in enumerate(f3):
      for off in (20,24,28,32,36,40,44):
        J.append((s.replace(F2,f).replace('BODY',b).replace('u32 z[36]','u32 z[%d]'%off),(i,j,off)))
if w=='c':
  s=open(S+'/hp/ks5.cpp').read(); init('00d87470',open(S+'/best/00d87470.cpp').read()); 
  print(s[s.index('struct LS'):s.index('// as')][-700:])
  s=A.replace('inline void zero()','inline void mi(const W& a, const W& b) { q = vec_min(a.q, b.q); } inline void ma(const W& a, const W& b) { q = vec_max(a.q, b.q); } inline void zero()')+'''struct Tr; extern const Tr idv __asm__("lbl_015571c0"); struct Sh { virtual ~Sh(); virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void ga(const Tr& t, float f, Aa& o) const; }; struct Ci { const Sh* m_0; u32 a[3]; };
struct LS { u32 z[6]; Ar<Ci> m_24; u32 y[3]; W m_48, m_64; void rb(); };
void LS::rb() { Aa o; m_24[0].m_0->ga(idv, 0.0f, o); for (int i = 1; i < m_24.size(); i++) { Aa a; m_24[i].m_0->ga(idv, 0.0f, a); UU } EE }
// as ._ZN2LS2rbEv 00d87470
'''
  gmk.Y='_ZN2LS2rbEv'
  h0='extern const float hf_[4] __asm__("lbl_0120e230"); static inline V4 half_() { return *(const V4*)hf_; }'; assert h0 in s
  HH=[h0,'extern V4 hh_ __asm__("lbl_0120e230"); static inline V4 half_() { return hh_; }','extern const V4 hh_ __asm__("lbl_0120e230"); static inline V4 half_() { return hh_; }','extern const V4 hh_ __asm__("lbl_0120e230"); static inline V4 half_() { return vec_ld(0, &hh_); }']
  U=['o.a.mi(o.a, a.a); o.b.ma(o.b, a.b);','o.b.ma(o.b, a.b); o.a.mi(o.a, a.a);','{ const V4 x = vec_min(o.a.q, a.a.q), y = vec_max(o.b.q, a.b.q); o.a.q = x; o.b.q = y; }','o.a.mi(o.a, a.a); o.b.ma(a.b, o.b);']
  E=['o.ce(m_64); o.ha(m_48);','m_64.q = vec_madd(half_(), vec_add(o.a.q, o.b.q), ZERO()); m_48.q = vec_madd(half_(), vec_sub(o.b.q, o.a.q), ZERO());','W d; d.sub(o.b, o.a); o.ce(m_64); m_48.q = vec_madd(half_(), d.q, ZERO());','W c, d; c.add(o.a, o.b); d.sub(o.b, o.a); m_64.q = vec_madd(half_(), c.q, ZERO()); m_48.q = vec_madd(half_(), d.q, ZERO());','W c; c.add(o.a, o.b); m_64.q = vec_madd(half_(), c.q, ZERO()); W d; d.sub(o.b, o.a); m_48.q = vec_madd(half_(), d.q, ZERO());','o.b.sub(o.b, o.a); W c;','const V4 A_ = o.a.q; const V4 B_ = o.b.q; m_64.q = vec_madd(half_(), vec_add(A_, B_), ZERO()); m_48.q = vec_madd(half_(), vec_sub(B_, o.a.q), ZERO());','W c = o.a; c.add(c, o.b); W d = o.b; d.sub(d, o.a); m_64.q = vec_madd(half_(), c.q, ZERO()); m_48.q = vec_madd(half_(), d.q, ZERO());','m_64.add(o.a, o.b); m_64.q = vec_madd(half_(), m_64.q, ZERO()); m_48.sub(o.b, o.a); m_48.q = vec_madd(half_(), m_48.q, ZERO());']
  for (a,h),(b,u),(c,e) in itertools.product(enumerate(HH),enumerate(U),enumerate(E)): J.append((s.replace(h0,h).replace('UU',u).replace('EE',e),(a,b,c)))
print(len(J)); ev(J,out='hp/la1'+w,top=4); raw(open(S+'/hp/la1%s.cpp'%w).read(),n=0,m=36)
