import sys,itertools; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); from n381 import *
HK=['-O3','-fno-strict-aliasing','-fno-exceptions']
P='''#include "wkc2.h"
struct K { u8 a, b; u16 c; };
struct Ls { K e[8]; u8 p; u8 n; int add(int, int, const K& k); int size() const { return n; } K& operator[](int i) { return e[i]; } int fnd(const K& k) const { for (int i = n - 1; i >= 0; i--) if (e[i].a == k.a && e[i].b == k.b) return i; return -1; } };
int Ls::add(int, int, const K& k) { %s }
'''
B=['int r = -1; int s = n; if (s <= 8) { for (int i = s - 1; i >= 0; i--) { if (e[i].a == k.a && e[i].b == k.b) return -1; } if (s < 8) { e[s] = k; n++; r = s; } } return r;','int s = n; if (s > 8) return -1; int i; for (i = s - 1; i >= 0; i--) { if (e[i].a == k.a && e[i].b == k.b) { return -1; } } int r; if (s < 8) { e[s].a = k.a; e[s].b = k.b; e[s].c = k.c; n++; r = s; } else r = -1; return r;','int s = n; if (s > 8) return -1; int i; for (i = s - 1; i >= 0; i--) { if (e[i].a == k.a && e[i].b == k.b) { return -1; } } int r = -1; if (s < 8) { e[s].a = k.a; e[s].b = k.b; e[s].c = k.c; n++; r = s; } return r;','int s = n; for (int i = s - 1; i >= 0; i--) { if (e[i].a == k.a && e[i].b == k.b) return -1; } if (s < 8) { e[s] = k; n++; return s; } return -1;',
'int s = n; if (s > 8) return -1; for (int i = s - 1; i >= 0; i--) { if (e[i].a == k.a && e[i].b == k.b) return -1; } if (s >= 8) return -1; e[s] = k; n++; return s;',
'int s = n; for (int i = s - 1; i >= 0; i--) { if (e[i].a == k.a && e[i].b == k.b) return -1; } if (s >= 8) return -1; e[s].a = k.a; e[s].b = k.b; e[s].c = k.c; n++; return s;',
'int s = n; if (s > 8) return -1; for (int i = s - 1; i >= 0; i--) { if (e[i].a == k.a && e[i].b == k.b) return -1; } if (s > 7) return -1; e[s].a = k.a; e[s].b = k.b; e[s].c = k.c; n++; return s;',
'int r = -1; if (n <= 8) { int s = n; for (int i = s - 1; i >= 0; i--) if (e[i].a == k.a && e[i].b == k.b) return r; if (s < 8) { e[s] = k; n++; r = s; } } return r;',
'if (n > 8) return -1; int s = n; for (int i = s - 1; i >= 0; i--) { if (e[i].a == k.a && e[i].b == k.b) return -1; } if (s >= 8) return -1; e[s] = k; n++; return s;',
'if (n > 8) return -1; int s = n; for (int i = s - 1; i >= 0; i--) { if (e[i].a == k.a && e[i].b == k.b) return -1; } if (s >= 8) return -1; e[s].a = k.a; e[s].b = k.b; e[s].c = k.c; n = n + 1; return s;']
J=[(P%x,str(i)) for i,x in enumerate(B)]
r=run('01021080','_ZN2Ls3addEiiRK1K',J,HK); print([(z[0],J[z[2]][1],z[1][:300] if z[0]>9000 else '') for z in r]); open(S+'/w66.cpp','w').write(J[r[0][2]][0])
b=open(S+'/w64.cpp').read(); b=b[:b.index('struct M3 {')]
b=b.replace('inline void sub(','inline void mul(const struct M3& m, const V4& v); inline void sub(',1)+'''struct M3 { V4 c0, c1, c2; };
inline void V4::mul(const M3& m, const V4& v) { @M }
struct M6 { M3 m[2][2]; };
struct V6 { V4 a, b; void mul(const M6& m, const V6& v); };
void V6::mul(const M6& m, const V6& v) { @C }
'''
z='(V){0.0f, 0.0f, 0.0f, 0.0f}'
Ms=['V q0 = v.q; V z = %s; V t = vec_madd(vec_splat(q0, 0), m.c0.q, z); t = vec_madd(vec_splat(q0, 1), m.c1.q, t); q = vec_madd(vec_splat(q0, 2), m.c2.q, t);'%z,
 'V z = %s; V x = vec_splat(v.q, 0), y = vec_splat(v.q, 1), w = vec_splat(v.q, 2); V t = vec_madd(x, m.c0.q, z); t = vec_madd(y, m.c1.q, t); q = vec_madd(w, m.c2.q, t);'%z,
 'V q0 = v.q; V z = %s; V x = vec_splat(q0, 0), y = vec_splat(q0, 1), w = vec_splat(q0, 2); V c0 = m.c0.q, c1 = m.c1.q, c2 = m.c2.q; V t = vec_madd(x, c0, z); t = vec_madd(y, c1, t); t = vec_madd(w, c2, t); q = t;'%z,
 'V q0 = v.q; V z = %s; V t0 = vec_madd(vec_splat(q0, 0), m.c0.q, z); V t1 = vec_madd(vec_splat(q0, 1), m.c1.q, t0); V t2 = vec_madd(vec_splat(q0, 2), m.c2.q, t1); q = t2;'%z]
Cs=['V4 t0, t1; a.mul(m.m[0][1], v.b); t0.mul(m.m[0][0], v.a); b.mul(m.m[1][1], v.b); t1.mul(m.m[1][0], v.a); a.add(t0); b.add(t1);',
 'V4 t0, t1; t0.mul(m.m[0][0], v.a); a.mul(m.m[0][1], v.b); t1.mul(m.m[1][0], v.a); b.mul(m.m[1][1], v.b); a.add(t0); b.add(t1);',
 'V4 t; t.mul(m.m[0][0], v.a); a.mul(m.m[0][1], v.b); a.add(t); t.mul(m.m[1][0], v.a); b.mul(m.m[1][1], v.b); b.add(t);',
 'V4 t0, t1; a.mul(m.m[0][1], v.b); b.mul(m.m[1][1], v.b); t0.mul(m.m[0][0], v.a); t1.mul(m.m[1][0], v.a); a.add(t0); b.add(t1);']
J=[(b.replace('@M',x).replace('@C',y),'%d%d'%(i,j)) for i,x in enumerate(Ms) for j,y in enumerate(Cs)]
r=run('010212d0','_ZN2V63mulERK2M6RKS_',J,HK); print([(z[0],J[z[2]][1],z[1][:300] if z[0]>9000 else '') for z in r][:9]); open(S+'/w67.cpp','w').write(J[r[0][2]][0])
