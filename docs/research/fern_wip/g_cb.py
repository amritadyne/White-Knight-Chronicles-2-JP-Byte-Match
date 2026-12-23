H='''#include "wkc2_vmath.h"
struct vecq;
struct S3 { vf4 m; inline S3(vf4 v) { m = v; } };
struct V3 { MEM inline V3() {} inline V3(vf4 v) { m = v; }
 inline V3 operator-(const V3& o) const { return V3(vec_sub(m, o.m)); }
 inline V3 operator+(const V3& o) const { return V3(vec_add(m, o.m)); }
 inline V3 operator*(float f) const { return V3(vec_madd(m, vsplat(f), VF4(0.0f))); }
 inline V3& operator+=(const V3& o) { m = vec_add(m, o.m); return *this; }
 inline V3& operator*=(float f) { m = vec_madd(m, vsplat(f), VF4(0.0f)); return *this; }
};
MORE
static inline void nrm(V3& r, const V3& v) { r.m = vec_madd(v.m, NORM, VF4(0.0f)); }
static inline void nrm(V3* r, const V3* v) { r->m = vec_madd(v->m, rsqrtf4(vec_splat(dot3(v->m, v->m), 0)), VF4(0.0f)); }
static inline V3 norm(const V3& v) { return V3(vec_madd(v.m, NORM, VF4(0.0f))); }
static inline vf4 norm(vf4 v) { return vec_madd(v, NORM2, VF4(0.0f)); }
static inline void addto(vf4* p, vf4 v) { *p = vec_add(*p, v); }
struct A { char p[224]; T e0; T f0; };
extern "C" RET fn_0053cb00(A* a, float f) {
    BODY
}
'''
def gen(R):
    t=H.replace('MEM',R(['vf4 m;','union { vf4 m; float f[4]; };','union { vf4 m; struct { float x, y, z, w; }; };','vf4 m; inline V3(const V3& o) { m = o.m; } inline V3& operator=(const V3& o) { m = o.m; return *this; }','union { vf4 m; float f[4]; }; inline V3(const V3& o) { m = o.m; } inline V3& operator=(const V3& o) { m = o.m; return *this; }']))
    t=t.replace('MORE',R(['','static inline void sub(V3* r, const V3* a, const V3* b) { r->m = vec_sub(a->m, b->m); }']))
    t=t.replace('NORM2',R(['rsqrtf4(vec_splat(dot3(v, v), 0))','vec_splat(rsqrtf4(dot3(v, v)), 0)'][:1])).replace('NORM',R(['rsqrtf4(vec_splat(dot3(v.m, v.m), 0))','rsqrtf4(S3(vec_splat(dot3(v.m, v.m), 0)).m)']))
    cls=R([0,1]); t=t.replace('T e0; T f0',('V3' if cls else 'vf4')+' e0; '+('V3' if cls else 'vf4')+' f0')
    if cls: b=R(['V3 d = a->f0 - a->e0; nrm(d, d); a->e0 += d * f;','V3 d = a->f0 - a->e0; nrm(&d, &d); a->e0 += d * f;','V3 d, e; d = a->f0 - a->e0; nrm(&e, &d); a->e0 += e * f;','V3 d, e; d = a->f0 - a->e0; nrm(e, d); a->e0 += e * f;','V3 d; d = a->f0 - a->e0; d = norm(d); a->e0 += d * f;','a->e0 += norm(a->f0 - a->e0) * f;','V3 d = a->f0 - a->e0; a->e0 += norm(d) * f;','V3 d = norm(a->f0 - a->e0); a->e0 += d * f;','V3 d = norm(a->f0 - a->e0) * f; a->e0 += d;','a->e0 = a->e0 + norm(a->f0 - a->e0) * f;','V3& p = a->e0; V3 d = a->f0 - p; p += norm(d) * f;','V3* p = &a->e0; V3 d = a->f0 - a->e0; d = norm(d); d *= f; *p += d;','V3 d = a->f0 - a->e0; d = norm(d); V3 e = d * f; a->e0 += e;'])
    else: b=R(['vf4 d = vec_sub(a->f0, a->e0); addto(&a->e0, vec_madd(norm(d), vsplat(f), VF4(0.0f)));','vf4 d = norm(vec_sub(a->f0, a->e0)); vf4 e = vec_madd(d, vsplat(f), VF4(0.0f)); addto(&a->e0, e);','vf4* p = &a->e0; vf4 d = norm(vec_sub(a->f0, *p)); *p = vec_add(*p, vec_madd(d, vsplat(f), VF4(0.0f)));'])
    ret=R(['void','T*','T&'])
    r={'void':'','T*':' return &a->e0;','T&':' return a->e0;'}[ret]
    return t.replace('RET',ret.replace('T','V3' if cls else 'vf4')).replace('BODY',b+r)
