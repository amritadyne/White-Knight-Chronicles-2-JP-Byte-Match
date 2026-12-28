from hv1 import *; from hpre import H; from cds import cds
A=H()+'''static inline V4 ZERO() { const V4 z = {0,0,0,0}; return z; }
static inline V4 sp(float f) { union { float f[4]; V4 q; } m; m.f[0] = f; return vec_splat(m.q, 0); }
struct Tr { hkV a, b, c, d; const hkV& col(int i) const { return (&a)[i]; } };
'''
w=sys.argv[1]
if w=='a':
  T=A+'''struct Cp { char p[16]; float m_16; float q[3]; hkV m_32, m_48; void ab(const Tr& t, float r, hkV* o) const; };
static inline void tp(hkV& o, const Tr& t, const hkV& p) { V4 x = vec_madd(vec_splat(p.q, 0), t.a.q, t.d.q); x = vec_madd(vec_splat(p.q, 1), t.b.q, x); x = vec_madd(vec_splat(p.q, 2), t.c.q, x); o.q = x; }
void Cp::ab(const Tr& t, float r, hkV* o) const { const V4 k = sp(m_16 + r); Tr l(t); hkV p, q; tp(q, l, m_48); tp(p, l, m_32); o[0].q = vec_sub(vec_min(p.q, q.q), k); o[1].q = vec_add(vec_max(vec_sld(p.q, p.q, 0), q.q), k); }
// as ._ZNK2Cp2abERK2TrfP3hkV 00d8b37c
'''
  tp='V4 x = vec_madd(vec_splat(p.q, 0), t.a.q, t.d.q); x = vec_madd(vec_splat(p.q, 1), t.b.q, x); x = vec_madd(vec_splat(p.q, 2), t.c.q, x); o.q = x;'
  tp2=tp
  for k,c in zip('abcd','0123'): tp2=tp2.replace('t.%s.q'%k,'t.col(%s).q'%c)
  T=T.replace(tp,tp2); r=cds('00d8b37c',T,[('tp',tp2,[tp]),('l','Tr l(t);',['Tr l; for (int i = 0; i < 4; i++) (&l.a)[i] = (&t.a)[i];','Tr l; l.a = t.a; l.b = t.b; l.c = t.c; l.d = t.d;','Tr l; (&l.a)[0] = t.col(0); (&l.a)[1] = t.col(1); (&l.a)[2] = t.col(2); (&l.a)[3] = t.col(3);']),('pq','hkV p, q; tp(q, l, m_48); tp(p, l, m_32);',['hkV z[2]; hkV& p = z[0]; hkV& q = z[1]; tp(q, l, m_48); tp(p, l, m_32);','struct { hkV a, b; } z; hkV& p = (&z.a)[0]; hkV& q = (&z.a)[1]; tp(q, l, m_48); tp(p, l, m_32);','hkV z[2]; hkV& p = z[0]; hkV& q = z[1]; for (int i = 1; i >= 0; i--) tp(z[i], l, (&m_32)[i]);']),
   ('o','o[0].q = vec_sub(vec_min(p.q, q.q), k); o[1].q = vec_add(vec_max(vec_sld(p.q, p.q, 0), q.q), k);',['const V4 u = vec_min(p.q, q.q); const V4 v = vec_max(vec_sld(p.q, p.q, 0), q.q); o[0].q = vec_sub(u, k); o[1].q = vec_add(v, k);','const hkV& a = p; const hkV& b = q; o[0].q = vec_sub(vec_min(a.q, b.q), k); o[1].q = vec_add(vec_max(vec_sld(a.q, a.q, 0), b.q), k);'])],secs=100,out='hp/ju2a')
  raw(r,n=0,m=60)
if w=='b':
  T=A+'''struct Rt { hkV a, b, c; }; extern "C" void qfr(hkV* q, const Rt* r) __asm__("fn_01057564");
struct St { hkV a, b, c, d, e; }; struct Ms { Tr a; St m_64; hkV m_144; };
static inline void tp(hkV& o, const Tr& t, const hkV& p) { V4 x = vec_madd(vec_splat(p.q, 0), t.col(0).q, ZERO()); x = vec_madd(vec_splat(p.q, 1), t.col(1).q, x); x = vec_madd(vec_splat(p.q, 2), t.col(2).q, x); o.q = vec_add(t.d.q, x); }
void f_(const Tr& t, Ms* m) { X }
// as ._Z2f_RK2TrP2Ms 00fd0bd4
'''
  X='m->m_144.zero(); hkV q; qfr(&q, (const Rt*)&t); CP St& s = m->m_64; s.c = q; s.d = q; float& w = ((float*)&s.a)[3]; const float k = w; tp(s.a, t, s.e); s.b = s.a; w = k; ((int*)&s.b)[3] = 0;'
  J=[]
  C=['(&m->a.a)[0] = t.col(0); (&m->a.a)[1] = t.col(1); (&m->a.a)[2] = t.col(2); (&m->a.a)[3] = t.col(3);','m->a.a = t.col(0); m->a.b = t.col(1); m->a.c = t.col(2); m->a.d = t.d;','m->a = t;','(&m->a.a)[0] = t.col(0); (&m->a.a)[1] = t.col(1); (&m->a.a)[2] = t.col(2); m->a.d = t.d;']
  W=['float& w = ((float*)&s.a)[3]; const float k = w; tp(s.a, t, s.e); s.b = s.a; w = k;','const float k = ((float*)&s.a)[3]; tp(s.a, t, s.e); s.b = s.a; ((float*)&s.a)[3] = k;','float& w = ((float*)&s.a)[3]; const float k = w; hkV r; tp(r, t, s.e); s.a = r; s.b = r; w = k;']
  Z=['((int*)&s.b)[3] = 0;','((float*)&s.b)[3] = 0.0f;','{ hkV& e = s.b; ((int*)&e)[3] = 0; }']
  for i,c in enumerate(C):
    for j,ww in enumerate(W):
      for l,z in enumerate(Z): J.append((T.replace('X }',X.replace('CP',c).replace(W[0],ww).replace(Z[0],z)+' }'),(i,j,l)))
  init('00fd0bd4',J[0][0]); ev(J,out='hp/v_00fd0bd4',top=5); raw(open(S+'/hp/v_00fd0bd4.cpp').read(),n=0,m=60)
