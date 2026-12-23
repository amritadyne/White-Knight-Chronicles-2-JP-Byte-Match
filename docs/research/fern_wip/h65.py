from h33 import *
t=open('build/try/ke/b2.cpp').read(); T={}
i=t.index('    v0 = vec_sub(l.f_30'); j=t.index('    return 0;\n}',i)
FN='''struct FV { vf4 m; inline FV(vf4 v) { m = v; } inline FV(float f) { m = vsplat(f); } inline float f() const { return vec_extract(m, 0); } inline operator float() const { return vec_extract(m, 0); } };
struct W3 { vf4 m; inline W3(vf4 v) : m(v) {} inline W3 operator-(const W3& o) const { return W3(vec_sub(m, o.m)); } };
static inline float d1(vf4 a, vf4 b) { return vec_extract(dot3(a, b), 0); }
static inline FV d2(W3 a, W3 b) { return FV(dot3(a.m, b.m)); }
static inline const FV d3(const W3& a, const W3& b) { return FV(dot3(a.m, b.m)); }
static inline float ls(const W3& a) { return d3(a, a); }
static inline float l2(W3 a) { return d2(a, a); }
static inline float d4(vf4 a) { vf4 r = dot3(a, a); return vec_extract(r, 0); }
static inline float d5(vf4 a) { vf4 r = dot3(a, a); return __builtin_vec_ext_v4sf(r, 0); }
static inline float d6(vf4 a) { return vec_extract(vec_splat(dot3(a, a), 0), 0); }
static inline float d7(vf4 a) { union { vf4 v; float f[4]; } u; u.v = dot3(a, a); return u.f[0]; }
static inline float d8(vf4 a) { float f; vec_ste(dot3(a, a), 0, &f); return f; }
'''
D={'1':'vf4 v = vec_sub(l.f_30, q0); float d = d1(v, v);','2':'W3 v = W3(l.f_30) - W3(q0); float d = d2(v, v);','3':'W3 v = W3(l.f_30) - W3(q0); float d = d3(v, v);','4':'float d = ls(W3(l.f_30) - W3(q0));','5':'float d = l2(W3(l.f_30) - W3(q0));','6':'float d = d4(vec_sub(l.f_30, q0));','7':'float d = d5(vec_sub(l.f_30, q0));','8':'float d = d7(vec_sub(l.f_30, q0));','9':'float d = d8(vec_sub(l.f_30, q0));'}
C={'a':'float r = f0 + f0; r = r * r; if (r >= d) return 1;\n','b':'if ((f0 + f0) * (f0 + f0) >= d) return 1;\n','c':'if (d <= (f0 + f0) * (f0 + f0)) return 1;\n','d':'bool b = d <= (f0 + f0) * (f0 + f0); return b;\n','e':'return (f0 + f0) * (f0 + f0) >= d;\n','f':'float r = f0 + f0; if (!(d > r * r)) return 1;'}
hd=t[:t.index('bool fn_0021d074')].replace('#include "wkc2_vmath.h"','')
hd=hd.replace('extern "C" {','extern "C" {\n#include "wkc2_vmath.h"\n}\n'+FN+'extern "C" {',1)
for (dn,d),(cn,c) in itertools.product(D.items(),C.items()):
    T[dn+cn]=hd+t[t.index('bool fn_0021d074'):i]+d+' '+c+t[j:]
if __name__=='__main__':
    go(0x21d074,T,10)
    open('build/try/ke/b3.cpp','w').write(T['2e'])
