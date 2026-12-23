D3=['{ vf4 r = vec_madd(a, b, VF4(0.0f)); r = vec_madd(vec_sld(a, a, 4), vec_sld(b, b, 4), r); return vec_madd(vec_sld(a, a, 8), vec_sld(b, b, 8), r); }',
'{ vf4 r = vec_madd(a, b, VF4(0.0f)); r = vec_madd(vec_sld(a, a, 4), vec_sld(b, b, 4), r); r = vec_madd(vec_sld(a, a, 8), vec_sld(b, b, 8), r); return r; }',
'{ vf4 r; r = vec_madd(a, b, VF4(0.0f)); vf4 s = vec_madd(vec_sld(a, a, 4), vec_sld(b, b, 4), r); vf4 t = vec_madd(vec_sld(a, a, 8), vec_sld(b, b, 8), s); return t; }',
'{ vf4 a1 = vec_sld(a, a, 4); vf4 b1 = vec_sld(b, b, 4); vf4 a2 = vec_sld(a, a, 8); vf4 b2 = vec_sld(b, b, 8); vf4 r = vec_madd(a, b, VF4(0.0f)); r = vec_madd(a1, b1, r); r = vec_madd(a2, b2, r); return r; }',
'{ vf4 r = vec_madd(a, b, VF4(0.0f)); vf4 x = vec_sld(a, a, 4); vf4 y = vec_sld(b, b, 4); r = vec_madd(x, y, r); x = vec_sld(x, x, 4); y = vec_sld(y, y, 4); return vec_madd(x, y, r); }']
FV=['struct FV { vf4 m; inline FV(vf4 v) { m = v; } inline FV(vf4 v, int s) { m = vec_splat(v, s); } inline float f() const { return vec_extract(m, 0); } inline operator float() const { return vec_extract(m, 0); } };',
'struct FV { vf4 m; inline FV(vf4 v) : m(v) {} inline FV(const FV& o) { m = o.m; } inline float f() const { return vec_extract(m, 0); } inline operator float() const { return f(); } };',
'struct FV { union { vf4 m; float s[4]; }; inline FV(vf4 v) { m = v; } inline float f() const { return vec_extract(m, 0); } inline operator float() const { return f(); } };']
XF=['static inline float xf(vf4 v) { return vec_extract(v, 0); }','static inline float xf(vf4 v) { return FV(v).f(); }','static inline float xf(const vf4& v) { return vec_extract(v, 0); }','static inline float xf(FV v) { return v; }','static inline float xf(vf4 v) { FV t(v); return t; }','static inline float xf(vf4 v) { float f = __builtin_vec_ext_v4sf(v, 0); return f; }','static inline float xf(const FV& v) { return v.f(); }','static inline float xf(vf4 v) { float f; f = vec_extract(v, 0); return f; }']
def head(R):
    t=R(['#include "wkc2_vmath.h"\n'])+'struct vecq;\n'+R(FV)+'\n'+R(XF)+'\nstatic inline '+R(['vf4 d3(vf4 a, vf4 b) ','vf4 d3(const vf4& a, const vf4& b) ','FV d3v(vf4 a, vf4 b) '])+R(D3)+'\n'
    if 'd3v' in t: t+='static inline vf4 d3(vf4 a, vf4 b) { return d3v(a, b).m; }\n'
    return t
