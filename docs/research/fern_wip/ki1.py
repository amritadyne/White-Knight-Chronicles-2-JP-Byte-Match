from hv1 import *; from cds import cds; from pm import PM as A; import itertools
w=sys.argv[1]
if w=='a':
  t=A+'''int f_(const M3& m, float t) { M3 r; const W& a = m.col(0); const W& b = m.col(1); const W& c = m.col(2); W& x = r.col(0); W& y = r.col(1); W& z = r.col(2);
 x.at(0) = a.at(0); y.at(1) = b.at(1); z.at(2) = c.at(2); ((int*)&x)[3] = 0; ((int*)&y)[3] = 0; ((int*)&z)[3] = 0; x.at(1) = b.at(0); y.at(0) = a.at(1); x.at(2) = c.at(0); z.at(0) = a.at(2); y.at(2) = c.at(1); z.at(1) = b.at(2);
 return E(0) && E(1) && E(2); }
// as ._Z2f_RK2M3f 00cc0ca4
'''.replace('E(0) && E(1) && E(2)','m.col(0).eq3(r.col(0), t) && m.col(1).eq3(r.col(1), t) && m.col(2).eq3(r.col(2), t)')
  r=cds('00cc0ca4',t,[('r','return m.col(0).eq3(r.col(0), t) && m.col(1).eq3(r.col(1), t) && m.col(2).eq3(r.col(2), t);',['if (!m.col(0).eq3(r.col(0), t)) return 0; if (!m.col(1).eq3(r.col(1), t)) return 0; return m.col(2).eq3(r.col(2), t);','return a.eq3(x, t) && b.eq3(y, t) && c.eq3(z, t);','if (!a.eq3(x, t)) return 0; if (!b.eq3(y, t)) return 0; return c.eq3(z, t);','return m.eqm(r, t);']),
   ('d','const W& a = m.col(0); const W& b = m.col(1); const W& c = m.col(2); W& x = r.col(0); W& y = r.col(1); W& z = r.col(2);',['W& x = r.col(0); W& y = r.col(1); W& z = r.col(2); const W& a = m.col(0); const W& b = m.col(1); const W& c = m.col(2);']),
   ('m','inline const W& col(int i) const { return (&a)[i]; } };',['inline const W& col(int i) const { return (&a)[i]; } inline int eqm(const M3& o, float t) const { return col(0).eq3(o.col(0), t) && col(1).eq3(o.col(1), t) && col(2).eq3(o.col(2), t); } };']),
   ('at','inline float& at(int i) { return ((float*)&q)[i]; }',['inline float& at(int i) { return ((UF*)this)->f[i]; }']),
   ('e','inline bool eq3(const W& b, float t) const { const V4 d = vec_andc(vec_sub(q, b.q), (V4)sg); U4 m = (U4)vec_cmpge(sp(t), d); m = vec_or(mk[14], m); return vec_all_eq(m, (U4)vec_splat_s32(-1)); }',['inline int eq3(const W& b, float t) const { const V4 d = vec_andc(vec_sub(q, b.q), (V4)sg); U4 m = (U4)vec_cmpge(sp(t), d); m = vec_or(mk[14], m); return vec_all_eq(m, (U4)vec_splat_s32(-1)); }'])],secs=70,out='hp/ki1a')
if w=='b':
  t=A+'''struct Tr { W t, r, s; }; struct Vb { char p[16]; int m_16, a, b, c, d; W* m_36; int m_40; void f(int off, const Tr& x); };
static inline V4 dup(V4 d) { return vec_splat(hsum(d), 0); }
inline void rd(W& o, const W& q_, const W& v) { const V4 q = q_.q; const V4 w = vec_splat(q, 3); W c; c.crs(q_, v); V4 r = vec_madd(v.q, vec_madd(w, w, kh), ZERO()); r = vec_madd(dup(vec_madd(q, v.q, ZERO())), q, r); r = vec_madd(w, c.q, r); o.q = vec_add(r, r); }
extern const U4 kw;
inline void qm(W& o, const W& a, const W& b) { W c; c.crs(a, b); V4 x = vec_madd(b.q, vec_splat(a.q, 3), c.q); x = vec_madd(a.q, vec_splat(b.q, 3), x); const V4 d = vec_madd(a.q, b.q, ZERO()); const V4 s = vec_sub(d, vec_splat(hsum(d), 0)); o.q = vec_sel(x, s, kw); }
void Vb::f(int off, const Tr& x) { for (int i = 0; i < m_40 / m_16; i++) { Tr& e = ((Tr*)m_36)[m_16 * i + off]; W p; rd(p, x.r, e.t); W s; s.mul4(x.s, e.s); e.t.add(x.t, p); e.s = s; qm(e.r, x.r, e.r); } }
// as ._ZN2Vb1fEiRK2Tr 00f819d0
'''
  r=cds('00f819d0',t,[('o','W p; rd(p, x.r, e.t); W s; s.mul4(x.s, e.s); e.t.add(x.t, p); e.s = s; qm(e.r, x.r, e.r);',['W p; rd(p, x.r, e.t); e.t.add(x.t, p); e.s.mul4(x.s, e.s); qm(e.r, x.r, e.r);','W p; rd(p, x.r, e.t); e.t.add(x.t, p); qm(e.r, x.r, e.r); e.s.mul4(x.s, e.s);','const Tr y = e; W p; rd(p, x.r, y.t); e.t.add(x.t, p); e.s.mul4(x.s, y.s); qm(e.r, x.r, y.r);','W p; rd(p, x.r, e.t); e.t.add(p, x.t); e.s.mul4(e.s, x.s); qm(e.r, x.r, e.r);']),
   ('q','V4 x = vec_madd(b.q, vec_splat(a.q, 3), c.q); x = vec_madd(a.q, vec_splat(b.q, 3), x);',['V4 x = vec_madd(a.q, vec_splat(b.q, 3), c.q); x = vec_madd(b.q, vec_splat(a.q, 3), x);'])],secs=50,out='hp/ki1b')
if w=='c':
  t=A+'''struct Tf { W a, b; int m_32, m_36; int p[2]; }; struct Sm { M3 r; W t; }; extern "C" void stub_g(Sm*, int) ; 
struct C1 { int a, b; int m_8; }; struct Ov; struct Ov { virtual void V0(); virtual void V1(); virtual void V2(); virtual void V3(); virtual void V4(); virtual void V5(); virtual void V6(); virtual void V7(); virtual void V8(); virtual void V9(); virtual void go(const Tf&, void*, int); }; 
struct Sx { V(0) }; 
'''
  raise SystemExit
raw(r,n=0,m=60)
