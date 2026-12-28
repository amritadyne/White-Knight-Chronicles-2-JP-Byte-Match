from hv1 import *; from hpre import H; from cds import cds
A=H()+'''static inline V4 ZERO() { const V4 z = {0,0,0,0}; return z; }
static inline V4 sp(float f) { union { float f[4]; V4 q; } m; m.f[0] = f; return vec_splat(m.q, 0); }
struct Tr { hkV a, b, c, d; };
'''
w=sys.argv[1]
if w=='a':
  T=A+'''struct Cp { char p[16]; float m_16; float q[3]; hkV m_32, m_48; void ab(const Tr& t, float r, hkV* o) const; };
static inline void tp(hkV& o, const Tr& t, const hkV& p) { V4 x = vec_madd(vec_splat(p.q, 0), t.a.q, t.d.q); x = vec_madd(vec_splat(p.q, 1), t.b.q, x); x = vec_madd(vec_splat(p.q, 2), t.c.q, x); o.q = x; }
void Cp::ab(const Tr& t, float r, hkV* o) const { const V4 k = sp(m_16 + r); Tr l(t); hkV p, q; tp(q, l, m_48); tp(p, l, m_32); o[0].q = vec_sub(vec_min(p.q, q.q), k); o[1].q = vec_add(vec_max(vec_sld(p.q, p.q, 0), q.q), k); }
// as ._ZNK2Cp2abERK2TrfP3hkV 00d8b37c
'''
  tp='V4 x = vec_madd(vec_splat(p.q, 0), t.a.q, t.d.q); x = vec_madd(vec_splat(p.q, 1), t.b.q, x); x = vec_madd(vec_splat(p.q, 2), t.c.q, x); o.q = x;'
  r=cds('00d8b37c',T,[('tr','hkV& o, const Tr& t,',['hkV& o, const Tr t,']),('l','Tr l(t);',['const Tr& l = t;','Tr l; l = t;','Tr l; l.a = t.a; l.b = t.b; l.c = t.c; l.d = t.d;']),('pq','hkV p, q;',['hkV q, p;','hkV z[2]; hkV& p = z[0]; hkV& q = z[1];']),
   ('tp',tp,['const V4 a = vec_splat(p.q, 0), b = vec_splat(p.q, 1), c = vec_splat(p.q, 2); V4 x = vec_madd(a, t.a.q, t.d.q); x = vec_madd(b, t.b.q, x); x = vec_madd(c, t.c.q, x); o.q = x;','const V4 q = p.q; const V4 a = vec_splat(q, 0), b = vec_splat(q, 1), c = vec_splat(q, 2); V4 x = vec_madd(a, t.a.q, t.d.q); x = vec_madd(b, t.b.q, x); x = vec_madd(c, t.c.q, x); o.q = x;']),
   ('o','o[0].q = vec_sub(vec_min(p.q, q.q), k); o[1].q = vec_add(vec_max(vec_sld(p.q, p.q, 0), q.q), k);',['const V4 u = vec_min(p.q, q.q); const V4 v = vec_max(vec_sld(p.q, p.q, 0), q.q); o[0].q = vec_sub(u, k); o[1].q = vec_add(v, k);','V4 v = vec_sld(p.q, p.q, 0); V4 u = vec_min(p.q, q.q); v = vec_max(v, q.q); u = vec_sub(u, k); v = vec_add(v, k); o[0].q = u; o[1].q = v;','const hkV& a = p; const hkV& b = q; o[0].q = vec_sub(vec_min(a.q, b.q), k); o[1].q = vec_add(vec_max(vec_sld(a.q, a.q, 0), b.q), k);'])],secs=100,out='hp/ju1a')
  raw(r,n=0,m=60)
if w=='b':
  T=A+'''struct Rt { hkV a, b, c; }; extern "C" void qfr(hkV* q, const Rt* r) __asm__("fn_01057564");
struct Ms { hkV a, b, c, d; hkV m_64, m_80, m_96, m_112; hkV m_128, m_144; };
static inline void tp(hkV& o, const Tr& t, const hkV& p) { V4 x = vec_madd(vec_splat(p.q, 0), t.a.q, ZERO()); x = vec_madd(vec_splat(p.q, 1), t.b.q, x); x = vec_madd(vec_splat(p.q, 2), t.c.q, x); o.q = vec_add(t.d.q, x); }
void f_(const Tr& t, Ms* m) { X }
// as ._Z2f_RK2TrP2Ms 00fd0bd4
'''
  X='m->m_144.zero(); hkV q; qfr(&q, (const Rt*)&t); m->a = t.a; m->b = t.b; m->c = t.c; m->d = t.d; m->m_96 = q; m->m_112 = q; const float w = ((float*)&m->m_64)[3]; tp(m->m_64, t, m->m_128); m->m_80 = m->m_64; ((float*)&m->m_64)[3] = w; ((float*)&m->m_80)[3] = 0;'
  go('00fd0bd4',T.replace('X }',X+' }'),[('i',('((float*)&m->m_80)[3] = 0;','((int*)&m->m_80)[3] = 0;')),('j',('const Tr& t, const hkV& p) {','const Tr& t, const hkV& p_) { const hkV p = p_;'))],sh=0); raw(open(S+'/hp/v_00fd0bd4.cpp').read(),n=0,m=60)
