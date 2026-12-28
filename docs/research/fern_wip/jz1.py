from hv1 import *; from hpre import H
A=H()+'''static inline V4 ZERO() { const V4 z = {0,0,0,0}; return z; } typedef vector unsigned int U4; typedef vector unsigned char B4;
extern const V4 k1, k2; extern const B4 pa, pb;
static inline V4 crs(V4 a, V4 b) { V4 x = vec_madd(vec_perm(a, a, pa), vec_perm(b, b, pb), ZERO()); return vec_nmsub(vec_perm(a, a, pb), vec_perm(b, b, pa), x); }
static inline float hs(V4 d) { V4 e = vec_add(d, vec_sld(d, d, 8)); e = vec_add(e, vec_sld(d, d, 4)); union { V4 q; float f[4]; } u; u.q = e; return u.f[0]; }
'''
T=[('00e01db4',A+'''struct Cn { char p[96]; V4 m_96, m_112, m_128; }; struct W { char p[116]; Cn* m_116; }; struct Ph { int a, b; W* m_8; char p[36]; int m_48[4], m_64[4]; void f(const V4* ab); };
static inline void cv(const Cn* c, const V4& v, V4 off, int* o) { union { V4 q; float f[4]; } u; u.q = vec_add(v, off); u.q = vec_min(vec_madd(u.q, c->m_128, ZERO()), k1); u.q = vec_max(u.q, k2); o[0] = (int)u.f[0]; o[1] = (int)u.f[1]; o[2] = (int)u.f[2]; o[3] = (int)u.f[3]; }
void Ph::f(const V4* ab) { const Cn* c = m_8->m_116; cv(c, ab[0], c->m_96, m_48); cv(c, ab[1], c->m_112, m_64); char* b = (char*)m_48; b[15] = 0; b[30] = 0; b[12] = 0; b[13] = 0; b[14] = 0; b[28] = 0; b[29] = 0; }
// as ._ZN2Ph1fEPKU8__vectorf 00e01db4
''',[]),
('00d738a8',A+'''int f_(const V4& p, const V4& a, const V4& b, const V4& c, float t) { const V4 ab = vec_sub(a, p), ac = vec_sub(b, p); const V4 e1 = vec_sub(b, a), e2 = vec_sub(c, a); int r = 0; const V4 n0 = crs(ab, ac); const V4 n = crs(e1, e2); if (hs(vec_madd(n0, n, ZERO())) >= t) { const V4 d = vec_sub(c, p); if (hs(vec_madd(crs(ac, d), n, ZERO())) >= t) { r = hs(vec_madd(crs(d, ab), n, ZERO())) >= t; } } return r; }
// as ._Z2f_RKU8__vectorfS1_S1_S1_f 00d738a8
''',[]),
('00fd20d4',A+'''struct Al { u16 t[6]; }; extern const Al kt; struct Md { char p[12]; u8 m_12, m_13; char q[2]; u16 m_16; void f(); };
void Md::f() { if (m_12 == 19) { m_12 = m_13; m_13 = 0; m_16 |= 1024; } if (m_12 == 24 || m_12 == 31) { const Al l = kt; for (int i = 0; i < 6; i += 2) if (m_16 & l.t[i]) { m_13 = l.t[i + 1]; m_16 &= ~l.t[i]; } } }
// as ._ZN2Md1fEv 00fd20d4
''',[]),
('00e7b540',A+'''struct Id { int a, b; }; struct Cd { u8 t, p, q, sz; Id id; int k; }; struct Bk { int n; int p[3]; }; struct Ls { Bk** d; };
Cd* f_(Ls* l, Id id, void** o) { Bk** d = l->d; Bk* b = d[0]; int i = 1; for (;;) { char* c = (char*)b + 16; char* const e = (char*)b + b->n + 16; do { Cd* k = (Cd*)c; switch (k->t) { case 0: c += k->sz; break; case 1: return 0; case 4: case 5: case 12: case 13: if (k->id.b == id.b && k->id.a == id.a) { *o = c + 32; return k; } c += k->sz; break; case 2: case 3: case 6: case 10: case 11: case 14: if (k->id.b == id.b && k->id.a == id.a) { *o = c + 16; return k; } c += k->sz; break; } } while (c < e); b = d[i++]; } }
// as ._Z2f_P2Ls2IdPPv 00e7b540
''',[]),
('00fe5938',A+'''struct Mo { char p[24]; float m_24; }; extern const Mo* const kg; struct Rt { V4 a, b, c; }; struct Bd { char p[48]; V4 m_48; char q[16]; Rt m_80; };
struct J { V4 m_0, m_16; float m_32[3]; }; struct In { V4 m_0; float m_16, q[3]; float m_32, q2[3]; float m_48, q3[3]; float m_64; }; struct Pr { char p[32]; float m_32; char q[124]; Bd* m_160; char q2[12]; Bd* m_176; };
static inline V4 rt(const Rt& t, V4 v) { const V4 x = vec_splat(v, 0), y = vec_splat(v, 1), z = vec_splat(v, 2); V4 r = vec_madd(x, t.a, ZERO()); r = vec_madd(y, t.b, r); return vec_madd(z, t.c, r); }
void f_(const In* i, const Pr* p, J** o) { J* j = *o; const Bd* a = p->m_160; const Bd* b = p->m_176; j->m_0 = rt(a->m_80, i->m_0); j->m_16 = rt(b->m_80, vec_sub(ZERO(), i->m_0)); V4 s = vec_madd(vec_madd(j->m_0, j->m_0, ZERO()), a->m_48, ZERO()); s = vec_add(s, vec_madd(vec_madd(j->m_16, j->m_16, ZERO()), b->m_48, ZERO())); const float f = i->m_64; const float inv = f / (hs(s) + kg->m_24); ((float*)&j->m_0)[3] = inv; const float g = -p->m_32; const float x = g * i->m_16 * f, y = g * i->m_32 * f, z = g * i->m_48 * f; ((float*)&j->m_16)[3] = z; J* k = *o; *o = k + 1; ((u8*)k)[3] = 13; k->m_32[0] = x; k->m_32[1] = y; k->m_32[2] = f; }
// as ._Z2f_PK2InPK2PrPP1J 00fe5938
'''.replace('float m_32[3]; };','float m_32[4]; };'),[])]
for a,t,v in T:
  try: go(a,t,v,sh=0,m=0); print(subprocess.getoutput('') if 0 else '')
  except Exception as e: print(a,str(e)[:300])
