#include "wkc2.h"
extern "C" {
#include "wkc2_vmath.h"
}
static inline vf4 spl(const float& x) { return vec_splat(vec_ld(0, &x), 0); }
struct V3 { vf4 m; inline V3() {} inline V3(vf4 v) : m(v) {} };
static inline vm_vec4 v4(V3 a, float w) { return vm_vec4(vec_sld(vec_sld(a.m, a.m, 12), vsplat(w), 4)); }
static inline vm_vec4 v40(V3 a) { return vm_vec4(vec_sld(vec_sld(a.m, a.m, 12), VF4(0.0f), 4)); }
struct M3 { V3 c0, c1, c2; inline M3() {} inline M3(vf4 q) { quat_mat3(q, &c0.m, &c1.m, &c2.m); } inline M3(const M3& o) { c0 = o.c0; c1 = o.c1; c2 = o.c2; } };
static inline vm_vec4 mulf(vm_vec4 a, vf4 s) { return vm_vec4(vec_madd(a.m, s, VF4(0.0f))); }
static inline vm_mat4 app(const vm_mat4& m, V3 s) { return vm_mat4(mulf(m.c0, vec_splat(s.m, 0)), mulf(m.c1, vec_splat(s.m, 1)), mulf(m.c2, vec_splat(s.m, 2)), m.c3); }
static inline vm_mat4 m4(const M3& r, V3 t) { return vm_mat4(v40(r.c0), v40(r.c1), v40(r.c2), v4(t, 1.0f)); }
struct N { char p[48]; V3 s; vf4 q; V3 t; vm_mat4 w; };
static inline vf4 rcp(vf4 a) { vf4 e = vec_re(a); return vec_madd(vec_nmsub(a, e, VF4(1.0f)), e, e); }
static inline vf4 neg(vf4 a) { return vec_xor(a, (vf4)vec_sl((vu4)vec_splat_s32(-1), (vu4)vec_splat_s32(-1))); }
struct T3 { V3 c0, c1, c2, c3; inline T3() {} inline T3(const T3& o) { c0 = o.c0; c1 = o.c1; c2 = o.c2; c3 = o.c3; } };
static inline T3 inv(const T3& t) { T3 r;
 vf4 t2 = cross3(t.c0.m, t.c1.m); vf4 t0 = cross3(t.c1.m, t.c2.m); vf4 t1 = cross3(t.c2.m, t.c0.m);
 vf4 i3 = neg(t.c3.m);
 vf4 d = dot3(t2, t.c2.m); d = vec_splat(d, 0); vf4 id = rcp(d);
 vf4 t3 = vec_mergeh(t0, t2); vf4 t4 = vec_mergel(t0, t2);
 vf4 i0 = vec_mergeh(t3, t1); vf4 x = vec_splat(i3, 0);
 vf4 i1 = vec_perm(t3, t1, (vector unsigned char){8,9,10,11,20,21,22,23,12,13,14,15,0,1,2,3}); vf4 i2 = vec_perm(t4, t1, (vector unsigned char){0,1,2,3,24,25,26,27,4,5,6,7,0,1,2,3});
 vf4 y = vec_splat(i3, 1); vf4 z = vec_splat(i3, 2);
 i3 = vec_madd(i0, x, VF4(0.0f)); i3 = vec_madd(i1, y, i3); i3 = vec_madd(i2, z, i3);
 i0 = vec_madd(i0, id, VF4(0.0f)); i1 = vec_madd(i1, id, VF4(0.0f)); i2 = vec_madd(i2, id, VF4(0.0f)); i3 = vec_madd(i3, id, VF4(0.0f));
 r.c0.m = i0; r.c1.m = i1; r.c2.m = i2; r.c3.m = i3; return r; }
static inline vm_mat4 mt(const T3& t) { return vm_mat4(v40(t.c0), v40(t.c1), v40(t.c2), v4(t.c3, 1.0f)); }
static inline V3 xyz(vm_vec4 v) { return V3(v.m); }
struct NW { char p[96]; vm_mat4 w; };
struct NT { char p[96]; T3 w; };
static inline T3 up(const vm_mat4& m) { T3 t; t.c0 = xyz(m.c0); t.c1 = xyz(m.c1); t.c2 = xyz(m.c2); t.c3 = xyz(m.c3); return t; }
static inline V3 xr(const vm_vec4& v) { return V3(v.m); }
static inline T3 ur(const vm_mat4& m) { T3 t; t.c0 = xr(m.c0); t.c1 = xr(m.c1); t.c2 = xr(m.c2); t.c3 = xr(m.c3); return t; }
struct NG { char p[96]; vm_mat4 w; inline const vm_mat4& g() const { return w; } inline vm_mat4 h() const { return w; } };
static inline vm_mat4 oi(const vm_mat4& m) { return mt(inv(up(m))); }
static inline vm_mat4 oj(const vm_mat4& m) { return mt(inv(ur(m))); }
extern "C" {
vm_mat4 fn_00b65280(NG* n) { vm_mat4 m = n->g(); return oj(m); }
}
