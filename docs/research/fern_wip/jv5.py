from hv1 import *; from hpre import H; import itertools
A=H()+'static inline V4 ZERO() { const V4 z = {0,0,0,0}; return z; }\nstatic inline V4 sp(float f) { union { float f[4]; V4 q; } m; m.f[0] = f; return vec_splat(m.q, 0); }\n'
T='''struct T4 { int a, b, c, d; }; extern T4 tab[]; extern float ftb[];
struct Cy { char p[32]; hkV m_32, m_48, m_64, m_80; const hkV& at(int i) const { return (&m_32)[i]; } void f(const u16* ix, int n, hkV* o) const; };
AM
void Cy::f(const u16* ix, int n, hkV* o) const { for (int i = 0; i < n; i++) { X W ix++; o++; } }
// as ._ZNK2Cy1fEPKtiP3hkV 00d93b88
'''
AM=['static inline void am(hkV& o, const hkV& a, V4 s) { o.q = vec_madd(a.q, s, o.q); }','static inline void am(hkV& o, const hkV& a, V4 s) { const V4 k = s; o.q = vec_madd(a.q, k, o.q); }','static inline void am(hkV& o, const hkV& a, float f) { union { float f[4]; V4 q; } m; m.f[0] = f; o.q = vec_madd(a.q, vec_splat(m.q, 0), o.q); }','static inline void am(hkV& o, const hkV& a, float f) { const V4 s = sp(f); const V4 k = o.q; o.q = vec_madd(a.q, s, k); }','static inline void am(hkV& o, const hkV& a, float f) { o.q = vec_madd(a.q, sp(f), o.q); }']
X=['*o = at(tab[ix[0]].a); am(*o, m_80, SS);','o->q = at(tab[ix[0]].a).q; am(*o, m_80, SS);','const hkV& c = at(tab[ix[0]].a); *o = c; am(*o, m_80, SS);','hkV& d = *o; d = at(tab[ix[0]].a); am(d, m_80, SS);','*o = at(tab[ix[0]].a); hkV e = *o; am(e, m_80, SS); *o = e;','const T4& t = tab[ix[0]]; *o = at(t.a); am(*o, m_80, SS);']
W=['union { u32 u[4]; V4 q; } w; w.q = o->q; w.u[3] = ix[0] | 0x3f000000; o->q = w.q;','{ hkV w = *o; ((u32*)&w)[3] = ix[0] | 0x3f000000; *o = w; }']
J=[]
for (a,m),(b,x),(c,w) in itertools.product(enumerate(AM),enumerate(X),enumerate(W)):
  J.append((A+T.replace('AM',m).replace('X W',x.replace('SS','sp(ftb[ix[0]])' if a<2 else 'ftb[ix[0]]')+' '+w),(a,b,c)))
init('00d93b88',J[0][0]); ev(J,out='hp/v_00d93b88',top=6); raw(open(S+'/hp/v_00d93b88.cpp').read(),n=0,m=60)
