from so import *
import sys; w=sys.argv[1]
if w=='1':
  solve('00e5ba2c','_ZN2Mo1fERK1W','''struct Tq { M3 r; W t; }; struct Mo { u32 z[8]; Tq x; void f(const W& q); };
extern "C" void fn_00c8945c(M3*, const W*);
<IDM>
void Mo::f(const W& q) { <B> }''',
  IDM=['static inline void idm(M3& m) { m.a.zero(); m.b.zero(); m.c.zero(); m.a.at(0) = 1.0f; m.b.at(1) = 1.0f; m.c.at(2) = 1.0f; }','static inline void idm(M3& m) { float* f = (float*)&m; m.a.zero(); m.b.zero(); m.c.zero(); f[0] = 1.0f; f[5] = 1.0f; f[10] = 1.0f; }','static inline void dg(M3& m, float f) { m.col(0).zero(); m.col(1).zero(); m.col(2).zero(); m.col(0).at(0) = f; m.col(1).at(1) = f; m.col(2).at(2) = f; } static inline void idm(M3& m) { dg(m, 1.0f); }','static inline void dg(M3& m, float f) { m.a.zero(); m.b.zero(); m.c.zero(); m.a.at(0) = f; m.b.at(1) = f; m.c.at(2) = f; } static inline void idm(M3& m) { dg(m, 1.0f); }'],
  B=['idm(x.r); x.t.zero(); fn_00c8945c(&x.r, &q);','idm(x.r); fn_00c8945c((M3*)&x.t, &q);','idm(x.r); fn_00c8945c((M3*)((char*)this + 80), &q);','M3& r = x.r; idm(r); fn_00c8945c((M3*)&x.t, &q);'])
if w=='2':
 for a,o in (('00f7ec30','')
  ,('00f93080','')):
  solve(a,'_Z1fPvS_S_jP2Qs','''struct Qs { W t, r, s; }; <IQC>
<NI>
void f(void*, void*, void*, u32 n, Qs* o) { <B> }''',
  IQC=['static const V4 iq_ = {0.0f,0.0f,0.0f,1.0f};','extern const V4 iq_ __asm__("lbl_0120e210");'],
  NI=['static inline void idt(Qs& o) { o.t.zero(); o.r.q = iq_; o.s.q = sp(1.0f); }','static inline void idt(Qs& o) { o.t.zero(); o.r.q = iq_; setall(o.s, 1.0f); }','static inline void idt(Qs& o) { V4* p = &o.t.q; p[0] = ZERO(); p[1] = iq_; p[2] = sp(1.0f); }'],
  B=['for (u32 i = 0; i < n; i++) idt(o[i]);','for (u32 i = 0; i < n; i++) { Qs& x = o[i]; idt(x); }','for (u32 i = 0; i < n; i++) idt(*(o + i));','for (u32 i = 0; i < n; i++) idt(*(Qs*)((char*)o + i * 48));','for (int i = 0; i < (int)n; i++) idt(o[i]);','if (n) { u32 i = 0; do { idt(o[i]); } while (++i < n); }'])
if w=='3':
  solve('00e89660','_Z1fRK2HsR1WS3_','''struct Hs { W c[4]; W p, x, h; }; <MS>
static inline void ne(W& o, const W& a) { o.q = vec_sub(ZERO(), a.q); }
<IV>
void f(const Hs& s, W& a, W& b) { <A> <B> <C> }''',
  MS=['extern const U4 wm_ __asm__("lbl_01221340");','extern U4 wm_ __asm__("lbl_01221340");','static const U4 wm_ = {0,0,0,0xffffffff};','static inline U4 wmf() { const U4 z = {0,0,0,0xffffffff}; return z; }\n#define wm_ wmf()\n','extern const u32 wmu[4] __asm__("lbl_01221340");\n#define wm_ (*(const U4*)wmu)\n'],
  IV=['static inline V4 iv(V4 d) { const V4 i = vec_re(d); return vec_madd(vec_nmsub(i, d, one_()), i, i); }','static inline V4 iv(V4 d) { const V4 o = one_(); const V4 i = vec_re(d); return vec_madd(vec_nmsub(i, d, o), i, i); }','static inline V4 iv(const V4& d) { const V4 i = vec_re(d); const V4 e = vec_nmsub(i, d, one_()); return vec_madd(e, i, i); }','static inline V4 iv(const V4& d) { V4 i = vec_re(d); i = vec_madd(vec_nmsub(i, d, one_()), i, i); return i; }','static inline V4 iv(V4 d) { V4 i = vec_re(d); V4 e = vec_nmsub(i, d, one_()); e = vec_madd(e, i, i); return e; }'],
  A=['ne(a, s.p);','a.q = vec_sub(ZERO(), s.p.q);'],
  B=['W h; h.q = vec_sel(s.h.q, one_(), wm_); b.q = iv(h.q); muls(b, b, sp(1.0f));','W h; h.q = vec_sel(s.h.q, one_(), wm_); h.q = iv(h.q); h.q = vec_madd(h.q, sp(1.0f), ZERO()); b.q = h.q;','W h; h.q = vec_sel(s.h.q, one_(), wm_); b.q = vec_madd(iv(h.q), sp(1.0f), ZERO());','W h, g; h.q = vec_sel(s.h.q, one_(), wm_); g.q = iv(h.q); b.mul(g, 1.0f);','b.q = vec_sel(s.h.q, one_(), wm_); b.q = vec_madd(iv(b.q), sp(1.0f), ZERO());','W h = s.h; h.q = vec_sel(h.q, one_(), wm_); b.q = vec_madd(iv(h.q), sp(1.0f), ZERO());','W h; h.q = vec_sel(s.h.q, one_(), wm_); muls(b, *(const W*)&(h.q = iv(h.q)), sp(1.0f));','W h; h.q = vec_sel(s.h.q, one_(), wm_); b.q = vec_madd(iv(h.q), sp(1.0f), ZERO());','W h; h.q = vec_sel(s.h.q, one_(), wm_); const V4 r = iv(h.q); b.q = vec_madd(r, sp(1.0f), ZERO());','const V4 k = sp(1.0f); W h; h.q = vec_sel(s.h.q, one_(), wm_); b.q = vec_madd(iv(h.q), k, ZERO());'],
  C=['{ const W& y = a; b.q = vec_add(b.q, y.q); }','const W t = b; b.add(t, a);','V4 t = b.q; t = vec_add(t, a.q); b.q = t;','b.add(b, a);','b.add(a, b);','b.q = vec_add(b.q, a.q);'])
