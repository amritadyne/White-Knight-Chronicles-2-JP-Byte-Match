from hv1 import *; import itertools
s=open(S+'/hp/ks4.cpp').read(); init('00d86e08',s); J=[]
h0='static inline V4 half_() { const V4 z = {0.5f,0.5f,0.5f,0.5f}; return z; }'; assert h0 in s
i=s.index('void LS::ra(Aa& o) {'); e=s.index('// as'); j=s.index('m_64.q =',i)
H=[h0,'extern V4 hh_; static inline V4 half_() { return hh_; }','extern const V4 hh_; static inline V4 half_() { return vec_ld(0, &hh_); }','static inline V4 half_() { static V4 z = {0.5f,0.5f,0.5f,0.5f}; return z; }','static inline V4 half_() { const V4 z = {0.5f,0.5f,0.5f,0.5f}; return vec_ld(0, &z); }','struct HH { V4 q; }; extern HH hh_; static inline V4 half_() { return hh_.q; }']
B=['m_64.q = vec_madd(half_(), avec(o), ZERO()); m_48.q = vec_madd(half_(), svec(o), ZERO()); ','cn(o, m_64); hl(o, m_48); ','o.ce(m_64); o.ha(m_48); ','o.ce2(m_64); o.ha2(m_48); ','m_64.am(o.a, o.b); m_48.sm(o.b, o.a); ','m_64.am(avec(o)); m_48.am(svec(o)); ','m_64.am2(avec(o)); m_48.am2(svec(o)); ']
M='inline void Aa::ce(W& r) const { r.q = vec_madd(half_(), vec_add(a.q, b.q), ZERO()); } inline void Aa::ha(W& r) const { r.q = vec_madd(half_(), vec_sub(b.q, a.q), ZERO()); } inline void Aa::ce2(W& r) const { r.add(a, b); r.q = vec_madd(half_(), r.q, ZERO()); } inline void Aa::ha2(W& r) const { r.sub(b, a); r.q = vec_madd(half_(), r.q, ZERO()); } inline void W::am(const W& a, const W& b) { q = vec_madd(half_(), vec_add(a.q, b.q), ZERO()); } inline void W::sm(const W& a, const W& b) { q = vec_madd(half_(), vec_sub(a.q, b.q), ZERO()); } inline void W::am(V4 x) { q = vec_madd(half_(), x, ZERO()); } inline void W::am2(V4 x) { q = vec_madd(x, half_(), ZERO()); } static inline void cn(const Aa& o, W& r) { r.q = vec_madd(half_(), avec(o), ZERO()); } static inline void hl(const Aa& o, W& r) { r.q = vec_madd(half_(), svec(o), ZERO()); }\n'
AV=[('vec_add(b.a.q, b.b.q)','vec_sub(b.b.q, b.a.q)'),('vec_add(b.b.q, b.a.q)','vec_sub(b.b.q, b.a.q)')]
for (a,h),(b,t),c in itertools.product(enumerate(H),enumerate(B),range(2)):
  x=s[:i]+M+s[i:j]+t+'}\n'+s[e:]
  if c: x=x.replace(*[AV[0][0],AV[1][0]])
  x=x.replace(h0,h).replace('struct Aa { W a, b;','struct Aa { W a, b; inline void ce(W&) const; inline void ha(W&) const; inline void ce2(W&) const; inline void ha2(W&) const;').replace('struct W { V4 q; W() {}','struct W { V4 q; W() {} inline void am(const W& a, const W& b); inline void sm(const W& a, const W& b); inline void am(V4 x); inline void am2(V4 x);')
  J.append((x,(a,b,c)))
ev(J,out='hp/ks5',top=6); raw(open(S+'/hp/ks5.cpp').read(),n=0,m=45)
