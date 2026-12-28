from hv1 import *; from hpre import H; from cds import cds
w=sys.argv[1]; T5={}
src=open(S+'/jz1.py').read(); A=eval(src[src.index("A=H()+")+2:src.index("\nT=[(")])
if w=='a':
  t=A+'''struct Cn { char p[96]; hkV m_96, m_112, m_128; }; struct W { char p[116]; Cn* m_116; }; struct Ph { int a, b; W* m_8; char p[36]; int m_48[4], m_64[4]; void f(const hkV* ab); }; extern const hkV c1, c2;
static inline void sc(hkV& u, const hkV& v, const hkV& off, const hkV& s) { u.q = vec_add(v.q, off.q); u.q = vec_madd(u.q, s.q, ZERO()); u.q = vec_min(u.q, c1.q); u.q = vec_max(u.q, c2.q); }
static inline void cv(int* o, const float* f) { o[0] = (int)f[0]; o[1] = (int)f[1]; o[2] = (int)f[2]; o[3] = (int)f[3]; }
void Ph::f(const hkV* ab) { const Cn* c = m_8->m_116; const hkV& s = c->m_128; hkV u; const float* const f = (const float*)&u; sc(u, ab[0], c->m_96, s); cv(m_48, f); sc(u, ab[1], c->m_112, s); cv(m_64, f); char* b = (char*)m_48; b[15] = 0; b[30] = 0; b[12] = 0; b[13] = 0; b[14] = 0; b[28] = 0; b[29] = 0; }
// as ._ZN2Ph1fEPK3hkV 00e01db4
'''
  r=cds('00e01db4',t,[('sc','u.q = vec_madd(u.q, s.q, ZERO()); u.q = vec_min(u.q, c1.q); u.q = vec_max(u.q, c2.q);',['V4 x = vec_madd(u.q, s.q, ZERO()); x = vec_min(x, c1.q); u.q = vec_max(x, c2.q);','V4 x = vec_madd(s.q, u.q, ZERO()); x = vec_min(x, c1.q); u.q = vec_max(x, c2.q);']),('f','const float* const f = (const float*)&u;',['const float (&f)[4] = *(const float (*)[4])&u;']),('cv','o[0] = (int)f[0]; o[1] = (int)f[1]; o[2] = (int)f[2]; o[3] = (int)f[3];',['for (int i = 0; i < 4; i++) o[i] = (int)f[i];']),('s','const hkV& s = c->m_128;',['const hkV& s = (&c->m_96)[2];'])],secs=50,out='hp/jz2a')
if w=='b':
  pre=A+'typedef void VV;\nint f_(const hkV& p, const hkV& a, const hkV& b, const hkV& c, float t) { '
  from oclimb import *
  st=['const V4 p0 = p.q;','const V4 a0 = a.q;','const V4 b0 = b.q;','const V4 c0 = c.q;','const V4 ab = vec_sub(a0, p0);','const V4 ac = vec_sub(b0, p0);','const V4 e1 = vec_sub(b0, a0);','const V4 e2 = vec_sub(c0, a0);','const V4 x1 = vec_perm(ab, ab, pa);','const V4 x2 = vec_perm(ab, ab, pb);','const V4 y1 = vec_perm(ac, ac, pa);','const V4 y2 = vec_perm(ac, ac, pb);','V4 n = vec_madd(vec_perm(e1, e1, pa), vec_perm(e2, e2, pb), ZERO());','n = vec_nmsub(vec_perm(e1, e1, pb), vec_perm(e2, e2, pa), n);','V4 q = vec_madd(x1, y2, ZERO());','q = vec_nmsub(x2, y1, q);']
  post=' if (hs(vec_madd(q, n, ZERO())) < t) return 0; const V4 d = vec_sub(c0, p0); const V4 z2 = vec_perm(d, d, pb); const V4 z1 = vec_perm(d, d, pa); V4 r = vec_madd(y1, z2, ZERO()); r = vec_nmsub(y2, z1, r); if (hs(vec_madd(r, n, ZERO())) < t) return 0; r = vec_madd(z1, x2, ZERO()); r = vec_nmsub(z2, x1, r); return !(t > hs(vec_madd(r, n, ZERO()))); }\n// as ._Z2f_RK3hkVS1_S1_S1_f 00d738a8\n'
  init('00d738a8',pre+post); r=climb(lambda q:pre+' '.join(q)+post,st,50,1,'hp/jz2b')
if w=='c':
  t=A+'''struct Al { struct P { u16 m, v; } t[3]; }; extern const Al kt; struct Fl { u16 s; void or_(int m) { s |= m; } void clr(int m) { s &= ~m; } u16 get(int m) const { return s & m; } }; struct Md { char p[12]; u8 m_12, m_13; char q[2]; Fl m_16; void f(); };
void Md::f() { if (m_12 == 19) { m_12 = m_13; m_13 = 0; m_16.or_(1024); } if (m_12 == 24 || m_12 == 31) { const Al l = kt; for (int i = 0; i < 3; i++) if (m_16.get(l.t[i].m)) { m_13 = l.t[i].v; m_16.clr(l.t[i].m); } } }
// as ._ZN2Md1fEv 00fd20d4
'''
  r=cds('00fd20d4',t,[('or','s |= m;',['s = s | m;','s = (u16)(s | m);']),('cl','s &= ~m;',['s = s & ~m;','s = (u16)(s & ~m);']),('g','u16 get(int m) const { return s & m; }',['int get(int m) const { return s & m; }','bool get(int m) const { return (s & m) != 0; }','u16 get(u16 m) const { return s & m; }','u16 get(u16 m) const { return (u16)(s & m); }']),
   ('m','if (m_16.get(l.t[i].m)) { m_13 = l.t[i].v; m_16.clr(l.t[i].m); }',['const Al::P& p = l.t[i]; if (m_16.get(p.m)) { m_13 = p.v; m_16.clr(p.m); }']),('c','void clr(int m)',['void clr(u16 m)'])],secs=50,out='hp/jz2c')
if w=='d':
  t=A+'''struct Id { int a, b; bool operator==(const Id& o) const { return b == o.b && a == o.a; } }; struct Cd { u8 t, p, q, sz; Id id; int k; }; struct Bk { int n; int p[3]; }; struct Ls { Bk** d; };
Cd* f_(Ls* l, Id id, void** o) { Bk** const d = l->d; int i = 0; Bk* b = d[i++]; for (;;) { char* c = (char*)b + 16; char* const e = (char*)b + (b->n + 16); do { Cd* k = (Cd*)c; switch (k->t) { case 0: c += k->sz; break; case 1: return 0; case 4: case 5: case 12: case 13: { void* const r = c + 32; if (k->id == id) { *o = r; return k; } c += k->sz; break; } case 2: case 3: case 6: case 10: case 11: case 14: { void* const r = c + 16; if (k->id == id) { *o = r; return k; } c += k->sz; break; } } } while (c < e); b = d[i++]; } }
// as ._Z2f_P2Ls2IdPPv 00e7b540
'''
  r=cds('00e7b540',t,[('id','k->id == id',['id == k->id']),('i','int i = 0;',['long i = 0;','s64 i = 0;','u32 i = 0;']),('op','bool operator==(const Id& o) const { return b == o.b && a == o.a; }',['bool operator==(const Id& o) const { return o.b == b && o.a == a; }','int operator==(const Id& o) const { return b == o.b && a == o.a; }']),('dd','Bk** const d = l->d;',['Bk** d = l->d;','Bk* const (&d)[1] = *(Bk* const (*)[1])l->d;']),('c','char* c = (char*)b + 16; char* const e = (char*)b + (b->n + 16);',['char* c = (char*)(b + 1); char* const e = (char*)b + b->n + 16;','char* c = (char*)(b + 1); char* const e = (char*)(b + 1) + b->n;'])],secs=50,out='hp/jz2d')
if w=='e':
  t=A+src[src.index("struct Mo { char p[24];"):src.index("'''.replace('float m_32[3]")].replace('float m_32[3]; };','float m_32[4]; };').replace('extern const Mo* const kg;','extern const Mo kg;').replace('kg->','kg.').replace('j->m_0 = rt(a->m_80, i->m_0); j->m_16 = rt(b->m_80, vec_sub(ZERO(), i->m_0));','const V4 n = i->m_0; const V4 nn = vec_sub(ZERO(), n); const V4 r0 = rt(a->m_80, n); j->m_0 = r0; const V4 r1 = rt(b->m_80, nn); j->m_16 = r1;').replace('j->m_0, j->m_0','r0, r0').replace('j->m_16, j->m_16','r1, r1')
  r=cds('00fe5938',t,[('x','const float x = g * i->m_16 * f, y = g * i->m_32 * f, z = g * i->m_48 * f;',['const float x = f * (g * i->m_16), y = f * (g * i->m_32), z = f * (g * i->m_48);']),('g','const float inv = f / (hs(s) + kg.m_24);',['const float inv = f / (kg.m_24 + hs(s));']),('k','k->m_32[0] = x; k->m_32[1] = y; k->m_32[2] = f;',['k->m_32[2] = f; k->m_32[0] = x; k->m_32[1] = y;'])],secs=50,out='hp/jz2e')
if w!='b': raw(r,n=0,m=36)
