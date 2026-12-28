from hv1 import *; from hpre import H
A=H()
SC=[l for l in open('src/game/hk3_00fd4360.cpp') if 'static inline int sc1' in l][0]; SC=SC[:SC.index('static inline int sc2')]
for a in ('00fd4324','00fd4498'):
  go(a,A+SC+'\nstruct Ev { int a, b; u32 m_8, m_12; ~Ev(); };\nEv::~Ev() { sc1(m_12, 106); sc1(m_8, 101); }\n// as ._ZN2EvD1Ev '+a+'\n',
   [('i',('u32 m_8, m_12','int m_8, m_12'))],m=20,sh=0)
go('00e61ed8',A+'struct Vs { char p[40]; hkV* m_40; void f(int s, int n, const hkV* v); };\nvoid Vs::f(int s, int n, const hkV* v) { for (int i = s; i < s + n; i++) { m_40[i] = *v++; } }\n// as ._ZN2Vs1fEiiPK3hkV 00e61ed8\n',
 [('b',('*v++','v[i - s]'))],sh=0)
go('00e67418',A+'struct Q { int a, b, c, m_12, m_16, m_20; hkBool f(int x, int n) const; };\nhkBool Q::f(int x, int n) const { return m_16 - m_20 - 16 >= ((m_12 == m_20) + n) * 128; }\n// as ._ZNK1Q1fEii 00e67418\n',
 [('x',('(m_12 == m_20) + n','n + (m_12 == m_20)')),('y',('(m_12 == m_20) + n','n + (m_12 == m_20 ? 1 : 0)')),('z',('return m_16','int k = n; if (m_12 == m_20) k++; return m_16'),('(m_12 == m_20) + n','k'))],sh=0)
go('00fd1ee0',A+'extern const V4 k1, k2;\nu32 f_(const V4& v) { union { V4 q; u32 u[4]; } t; t.q = vec_add(vec_madd(v, k1, (V4)vec_splat_u32(0)), k2); return (((t.u[2] >> 6) & 255 | ((t.u[3] >> 6) & 255) << 8) << 16) | ((t.u[0] >> 6) & 255) | ((t.u[1] >> 6) & 255) << 8; }\n// as ._Z2f_RKU8__vectorf 00fd1ee0\n',[],sh=0)
go('00c93590',A+'struct El { int a[6]; }; struct Ls { int a; Ls* m_n; char p[16]; El* m_24; int m_28; El* f(int i); };\nEl* Ls::f(int i) { int t = m_28; for (Ls* p = m_n; p; p = p->m_n) t += p->m_28; int k = i - t; Ls* p = this; do { k += p->m_28; if (k >= 0) return p->m_24 + k; p = p->m_n; } while (p); return m_24; }\n// as ._ZN2Ls1fEi 00c93590\n',
 [('w',('do { k += p->m_28; if (k >= 0) return p->m_24 + k; p = p->m_n; } while (p);','while (p) { k += p->m_28; if (k >= 0) return p->m_24 + k; p = p->m_n; }')),('f',('Ls* p = this; do { k += p->m_28; if (k >= 0) return p->m_24 + k; p = p->m_n; } while (p);','for (Ls* p = this; p; p = p->m_n) { k += p->m_28; if (k >= 0) return p->m_24 + k; }')),
 ('g',('int t = m_28; for (Ls* p = m_n; p; p = p->m_n) t += p->m_28; int k = i - t; Ls* p = this; do { k += p->m_28; if (k >= 0) return p->m_24 + k; p = p->m_n; } while (p);','int t = 0; { Ls* p = this; do { t += p->m_28; p = p->m_n; } while (p); } int k = i - t; for (Ls* p = this; p; p = p->m_n) { k += p->m_28; if (k >= 0) return p->m_24 + k; }')),
 ('h',('int t = m_28; for (Ls* p = m_n; p; p = p->m_n) t += p->m_28; int k = i - t; Ls* p = this; do { k += p->m_28; if (k >= 0) return p->m_24 + k; p = p->m_n; } while (p);','int t = 0; for (Ls* p = this; p; p = p->m_n) t += p->m_28; int k = i - t; for (Ls* p = this; p; p = p->m_n) { k += p->m_28; if (k >= 0) return &p->m_24[k]; }'))],sh=0)
