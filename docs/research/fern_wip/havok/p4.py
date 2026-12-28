from so import *
import sys; w=sys.argv[1]
if w in '12':
  HB0=1
  solve('00fd6de0' if w=='1' else '00fd7ed0','_Z1fRK2M3S1_','''<HB>
<LE>
hkB f(const M3& a, const M3& b) { <B> }''',
  HB=[h for c in ('char','signed char') for h in ('struct hkB { %s b; hkB() {} hkB(int x) : b(x) {} };'%c,'struct hkB { %s b; hkB() {} hkB(int x) { b = x; } };'%c,'struct hkB { %s b; hkB() {} hkB(int x) { b = x; } hkB(const hkB& o) : b(o.b) {} hkB& operator=(const hkB& o) { b = o.b; return *this; } };'%c)],
  
  LB=['static inline int ale(V4 a) { if (vec_all_gt(ZERO(), a)) return 1; if (vec_all_eq(a, ZERO())) return 1; if (vec_all_gt(a, ZERO())) return 1; return 0; }','static inline int ale(V4 a) { if (vec_all_ne((U4)vec_cmpgt(ZERO(), a), (U4)vec_splat_s32(0)) || vec_all_ne((U4)vec_cmpeq(a, ZERO()), (U4)vec_splat_s32(0)) || vec_all_ne((U4)vec_cmpgt(a, ZERO()), (U4)vec_splat_s32(0))) return 1; return 0; }'],
  LE=['<LB>','<LB>','static inline <AT> ale(V4 a) { return vec_all_ne((U4)vec_cmpgt(ZERO(), a), (U4)vec_splat_s32(0)) || vec_all_ne((U4)vec_cmpeq(a, ZERO()), (U4)vec_splat_s32(0)) || vec_all_ne((U4)vec_cmpgt(a, ZERO()), (U4)vec_splat_s32(0)); }',
   'static inline <AT> an(vector bool int m) { return vec_all_ne((U4)m, (U4)vec_splat_s32(0)); }\nstatic inline <AT> ale(V4 a) { return an(vec_cmpgt(ZERO(), a)) || an(vec_cmpeq(a, ZERO())) || an(vec_cmpgt(a, ZERO())); }',
   'static inline <AT> ale(V4 a) { const V4 z = ZERO(); const U4 k = (U4)vec_splat_s32(0); return vec_all_ne((U4)vec_cmpgt(z, a), k) || vec_all_ne((U4)vec_cmpeq(a, z), k) || vec_all_ne((U4)vec_cmpgt(a, z), k); }',
   'static inline <AT> ale(V4 a) { const V4 z = ZERO(); const U4 k = (U4)vec_splat_s32(0); if (vec_all_ne((U4)vec_cmpgt(z, a), k)) return true; if (vec_all_ne((U4)vec_cmpeq(a, z), k)) return true; return vec_all_ne((U4)vec_cmpgt(a, z), k); }',
   'static inline <AT> ale(V4 a) { const V4 z = ZERO(); if (vec_all_gt(z, a)) return true; if (vec_all_eq(a, z)) return true; return vec_all_gt(a, z); }'],
  AT=['int'],
  D1=['vec_sub(b.col(i).q, a.col(i).q)'],
  IN=['hkB r(1);','hkB r; r.b = 1;','int r = 1;','char r = 1;'],
  B=['<IN> for (int i = 0; i < 3; i++) { const int t = ale(<D1>); r.b = r.b ? t : 0; } return r;','<IN> for (int i = 0; i < 3; i++) { const int t = ale(<D1>); r.b = r.b && t; } return r;','<IN> for (int i = 0; i < 3; i++) { hkB t(ale(<D1>)); r.b = r.b && t.b; } return r;','<IN> for (int i = 0; i < 3; i++) { hkB t(ale(<D1>)); r.b = r.b ? t.b : 0; } return r;','<IN> for (int i = 0; i < 3; i++) { W d; d.sub(b.col(i), a.col(i)); const int t = ale(d.q); r.b = r.b ? t : 0; } return r;','<IN> for (int i = 0; i < 3; i++) { W d; d.sub(b.col(i), a.col(i)); hkB t(ale(d.q)); r.b = r.b && t.b; } return r;','<IN> for (int i = 0; i < 3; i++) { const int t = ale(<D1>); if (r.b) r.b = t; else r.b = 0; } return r;','<IN> for (int i = 0; i < 3; i++) { const int t = ale(<D1>); if (!r.b) r.b = 0; else r.b = t; } return r;','<IN> for (int i = 0; i < 3; i++) { const int t = ale(<D1>); if (r.b) r.b = t; } return r;','<IN> for (int i = 0; i < 3; i++) { const int t = ale(<D1>); const int u = r.b; r.b = 0; if (u) r.b = t; } return r;'] + ([] if 1 else ['']))
if w=='3':
  solve('00e5a088','_ZN2Mo1fERK1WS2_P2Rb','''struct Rb; extern "C" { void fn_00c91ca4(const Rb*); void fn_00c922e8(const Rb*); }
<IDM>
struct Mo { u32 z[6]; Rb* p; u32 y[5]; Tf4 a, b; void f(const W& q, const W& r, Rb* n); };
void Mo::f(const W& q, const W& r, Rb* n) { <R> <I> <C> }''',
  R=['if (n) fn_00c91ca4(n); if (p) fn_00c922e8(p); p = n;'],
  IDM=['static inline void idm(M3& m) { m.a.zero(); m.b.zero(); m.c.zero(); m.a.at(0) = 1.0f; m.b.at(1) = 1.0f; m.c.at(2) = 1.0f; }','static inline void dg(M3& m, float f) { m.col(0).zero(); m.col(1).zero(); m.col(2).zero(); m.col(0).at(0) = f; m.col(1).at(1) = f; m.col(2).at(2) = f; } static inline void idm(M3& m) { dg(m, 1.0f); }','static inline void dg(M3& m, float f) { m.a.zero(); m.b.zero(); m.c.zero(); m.a.at(0) = f; m.b.at(1) = f; m.c.at(2) = f; } static inline void idm(M3& m) { dg(m, 1.0f); }'],
  IT=['static inline void idt(Tf4& t) { idm((M3&)t); t.c3.zero(); }'],
  I=['idm((M3&)a); a.c3.zero(); idm((M3&)b); b.c3.zero();','{ Tf4& t = a; idm((M3&)t); t.c3.zero(); } { Tf4& t = b; idm((M3&)t); t.c3.zero(); }'],
  C=['a.c3 = q; b.c3 = r;','a.col(3) = q; b.col(3) = r;'])
