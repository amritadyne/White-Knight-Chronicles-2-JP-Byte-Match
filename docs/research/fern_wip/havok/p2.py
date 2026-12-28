from so import *
import sys; w=sys.argv[1]
if w=='1':
  K0=['x.a.q = vec_max(<M>); x.b.q = vec_min(vec_add(c.q, sp(k)), a.b.q);','const V4 s = sp(k); x.a.q = vec_max(<M>); x.b.q = vec_min(vec_add(c.q, s), a.b.q);','W s; setall(s, k); W e; e.add(c, s); x.a.q = vec_max(<M>); x.b.q = vec_min(e.q, a.b.q);','W e; e.q = vec_add(c.q, sp(k)); x.a.q = vec_max(<M>); x.b.q = vec_min(e.q, a.b.q);','W e; e.q = vec_add(c.q, sp(k)); x.a.q = vec_max(<M>); x.b.q = vec_min(a.b.q, e.q);']
  solve('00d89748','_ZN2Sp1fERK2AaPv','''struct Sp { u32 z[5]; void* m; u32 y[2]; W r; void f(const Aa& a, void* o); }; struct Rr { W q[5]; ~Rr() {} }; extern "C" Rr fn_00ed48e8(void*, const Aa&, void*);
void Sp::f(const Aa& a, void* o) { <B> }''',
  B=['const W& c = r; const float k = 1.0f / c.at(3); Aa x; <K> <R>','Aa x; const W& c = r; const float k = 1.0f / c.at(3); <K> <R>','Aa x; const W& c = r; const float k = 1.0f / r.at(3); <K> <R>','Aa x; const float k = 1.0f / r.at(3); <K> <R>','const float k = 1.0f / r.at(3); Aa x; <K> <R>','Aa x; float k = r.at(3); k = 1.0f / k; <K> <R>'],
  K=K0+[x.replace('c.q','r.q').replace('c,','r,') for x in K0],
  M=['c.q, a.a.q','r.q, a.a.q','a.a.q, c.q'],R=['fn_00ed48e8(m, x, o);','Rr z = fn_00ed48e8(m, x, o);'])
if w=='2':
  solve('00d8b0b4','_Z1fRK1WS1_S1_RS_','''<HS>
static inline float dt(const W& a, const W& b) { return fst(hs(vec_madd(a.q, b.q, ZERO()))); }
void f(const W& p, const W& a, const W& b, W& o) { W d, e; <D> <N> <C> }''',
  HS=['static inline V4 hs(V4 d) { const V4 e = vec_add(d, vec_sld(d, d, 8)); return vec_add(e, vec_sld(d, d, 4)); }'],
  D=['d.sub(b, a); e.sub(a, p);','e.sub(a, p); d.sub(b, a);'],
  N=['const float n = -dt(d, e); const float l = dt(d, d);','const float n = -dt(e, d); const float l = dt(d, d);','const float x = dt(d, e); const float l = dt(d, d); const float n = -x;','const float l = dt(d, d); const float n = -dt(d, e);'],
  C=['if (n <= 0.0f) { o = a; return; } if (l <= n) { o = b; return; } <X>','if (n <= 0.0f) o = a; else if (l <= n) o = b; else { <X> }','if (n > 0.0f) { if (l > n) { <X> } else o = b; } else o = a;'],
  X=['o.q = vec_madd(d.q, sp(n / l), a.q);','const float t = n / l; o.q = vec_madd(d.q, sp(t), a.q);'])
if w=='3':
  solve('00dfee58','_ZNK2Mo1fERK1WS2_RfS3_','''struct Mo { u32 z[24]; W c; u32 y[20]; W ii; W lv; W av; <F> void f(const W& p, const W& n, float& a, float& b) const; };
<HS>
static inline V4 dv(const W& a, const W& b) { return hs(vec_madd(a.q, b.q, ZERO())); }
void Mo::f(const W& p, const W& n, float& a, float& b) const { <B> }''',
  HS=['static inline V4 hs(V4 d) { const V4 e = vec_add(d, vec_sld(d, d, 8)); return vec_add(e, vec_sld(d, d, 4)); }'],
  F=[""],RR=["W r, x; r.sub(p, c);","W x, r; r.sub(p, c);","W x; x.sub(p, c); W& r = x;"],XC=["x.crs(n, r);"],
  B=['<RR> <XC> <G> <E>'],
  G=['const V4 l = vec_add(dv(x, av), dv(lv, n)); const V4 mm = dv(x, x); a = fst(l); const float m = fst(mm);','const V4 mm = dv(x, x); const V4 l = vec_add(dv(x, av), dv(lv, n)); a = fst(l); const float m = fst(mm);','const float l = fst(vec_add(dv(x, av), dv(lv, n))); a = l; const float m = fst(dv(x, x));','const float m = fst(dv(x, x)); const float l = fst(vec_add(dv(x, av), dv(lv, n))); a = l;','const V4 l = dv(lv, n); const V4 q = vec_add(dv(av, x), l); a = fst(q); const float m = fst(dv(x, x));'],
  E=['b = ii.at(0) * m + ii.at(3);','const W& i = ii; b = i.at(0) * m + i.at(3);','const float* i = (const float*)&ii; b = i[0] * m + i[3];','const W& i = ii; const float x0 = i.at(0), x3 = i.at(3); b = x0 * m + x3;','const W* i = &ii; b = i->at(0) * m + i->at(3);'])
