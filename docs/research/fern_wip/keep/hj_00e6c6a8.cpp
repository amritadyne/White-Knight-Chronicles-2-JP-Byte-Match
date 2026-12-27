/* Inline vector maths functions, as the original's compiled code shows them:
 * dot products, square roots, division, sine and cosine (the simdmath and
 * vectormath way) and Havok's versions. tools/vmath.py finds them in the
 * original and the lifter writes calls to them (VEC_LIB).
 * Apart from wkc2.h: any declaration added there changes the code GCC makes
 * for a few functions in files that never use it. */


typedef vector float vf4;
typedef vector unsigned int vu4;
typedef vector signed int vs4;
#define VF4(x) ((vf4){x, x, x, x})
#define VU4(x) ((vu4){x, x, x, x})
#define VS4(x) ((vs4){x, x, x, x})

static inline vf4 dot3(vf4 a, vf4 b) {
    vf4 r = vec_madd(a, b, VF4(0.0f));
    r = vec_madd(vec_sld(a, a, 4), vec_sld(b, b, 4), r);
    return vec_madd(vec_sld(a, a, 8), vec_sld(b, b, 8), r);
}

static inline vf4 dot4(vf4 a, vf4 b) {
    vf4 r = vec_madd(a, b, VF4(0.0f));
    r = vec_madd(vec_sld(a, a, 4), vec_sld(b, b, 4), r);
    return vec_add(vec_sld(r, r, 8), r);
}

static inline vf4 cross3(vf4 a, vf4 b) {
    vector unsigned char yzx = (vector unsigned char){4, 5, 6, 7, 8, 9, 10, 11, 0, 1, 2, 3, 12, 13, 14, 15};
    vector unsigned char zxy = (vector unsigned char){8, 9, 10, 11, 0, 1, 2, 3, 4, 5, 6, 7, 12, 13, 14, 15};
    vf4 t0 = vec_perm(a, a, yzx);
    vf4 t1 = vec_perm(b, b, zxy);
    vf4 t2 = vec_perm(a, a, zxy);
    vf4 t3 = vec_perm(b, b, yzx);
    vf4 r = vec_madd(t0, t1, VF4(0.0f));
    return vec_nmsub(t2, t3, r);
}

static inline vf4 sqrtf4(vf4 x) {
    vf4 zero = VF4(0.0f);
    vf4 half = VF4(0.5f);
    vf4 one = VF4(1.0f);
    vf4 y0 = vec_rsqrte(x);
    vu4 cmp = vec_or((vu4)vec_cmpeq(x, zero), (vu4)vec_cmpeq(y0, zero));
    vf4 y0x = vec_madd(y0, x, zero);
    vf4 y0xh = vec_madd(y0x, half, zero);
    vf4 y1 = vec_nmsub(y0, y0x, one);
    y1 = vec_madd(y1, y0xh, y0x);
    return vec_sel(y1, x, cmp);
}

static inline vf4 rsqrtf4(vf4 x) {
    vf4 zero = VF4(0.0f);
    vf4 half = VF4(0.5f);
    vf4 one = VF4(1.0f);
    vf4 y0 = vec_rsqrte(x);
    vf4 y0x = vec_madd(y0, x, zero);
    vf4 y0h = vec_madd(y0, half, zero);
    vf4 y1 = vec_nmsub(y0, y0x, one);
    y1 = vec_madd(y1, y0h, y0);
    return vec_sel(y0, y1, vec_cmpeq(y1, y1));
}

static inline vf4 divf4(vf4 a, vf4 b) {
    vf4 y0 = vec_re(b);
    vf4 q0 = vec_madd(a, y0, (vf4)vec_sl(vec_splat_u32(-1), vec_splat_u32(-1)));
    vf4 y1 = vec_nmsub(b, y0, VF4(1.0f));
    vf4 q1 = vec_madd(y1, q0, q0);
    return vec_sel(q0, q1, vec_cmpeq(q1, q1));
}

static inline void sincosf4(vf4 x, vf4* s, vf4* c) {
    vf4 xl, xl2, xl3, qf, ct, st, cx, sx;
    vs4 q, os, oc;
    vu4 ms, mc;
    vu4 sign = (vu4)vec_sl(vec_splat_u32(-1), vec_splat_u32(-1));
    xl = vec_madd(x, VF4(0.63661977236f), VF4(0.0f));
    xl = vec_add(xl, vec_sel(VF4(0.5f), xl, sign));
    q = vec_cts(xl, 0);
    os = vec_and(q, vec_splat_s32(3));
    oc = vec_add(vec_splat_s32(1), os);
    qf = vec_ctf(q, 0);
    xl = vec_nmsub(qf, VF4(1.57079625129f), x);
    xl = vec_nmsub(qf, VF4(7.54978995489E-8f), xl);
    xl2 = vec_madd(xl, xl, VF4(0.0f));
    xl3 = vec_madd(xl2, xl, VF4(0.0f));
    ct = vec_madd(xl2, VF4(-0.0013602249f), VF4(0.0416566950f));
    st = vec_madd(xl2, VF4(-0.0001950727f), VF4(0.0083320758f));
    ct = vec_madd(ct, xl2, VF4(-0.4999990225f));
    st = vec_madd(st, xl2, VF4(-0.1666665247f));
    cx = vec_madd(ct, xl2, VF4(1.0f));
    sx = vec_madd(st, xl3, xl);
    ms = (vu4)vec_cmpeq(vec_and(os, vec_splat_s32(1)), vec_splat_s32(0));
    mc = (vu4)vec_cmpeq(vec_and(oc, vec_splat_s32(1)), vec_splat_s32(0));
    *s = vec_sel(cx, sx, ms);
    *c = vec_sel(cx, sx, mc);
    ms = (vu4)vec_cmpeq(vec_and(os, vec_splat_s32(2)), vec_splat_s32(0));
    mc = (vu4)vec_cmpeq(vec_and(oc, vec_splat_s32(2)), vec_splat_s32(0));
    *s = vec_sel((vf4)vec_xor(sign, (vu4)*s), *s, ms);
    *c = vec_sel((vf4)vec_xor(sign, (vu4)*c), *c, mc);
}

/* sce vectormath's matrices and quaternions (columns as vectors). */
#define VM_YZXW ((vector unsigned char){4, 5, 6, 7, 8, 9, 10, 11, 0, 1, 2, 3, 12, 13, 14, 15})
#define VM_ZXYW ((vector unsigned char){8, 9, 10, 11, 0, 1, 2, 3, 4, 5, 6, 7, 12, 13, 14, 15})
#define VM_X ((vu4){0xffffffff, 0x00000000, 0x00000000, 0x00000000})
#define VM_Y ((vu4){0x00000000, 0xffffffff, 0x00000000, 0x00000000})
#define VM_Z ((vu4){0x00000000, 0x00000000, 0xffffffff, 0x00000000})
#define VM_W ((vu4){0x00000000, 0x00000000, 0x00000000, 0xffffffff})

static inline vf4 mat4_vec(vf4 c0, vf4 c1, vf4 c2, vf4 c3, vf4 b) {
    vf4 x = vec_splat(b, 0);
    vf4 y = vec_splat(b, 1);
    vf4 z = vec_splat(b, 2);
    vf4 w = vec_splat(b, 3);
    vf4 t0 = vec_madd(c0, x, VF4(0.0f));
    vf4 t1 = vec_madd(c1, y, VF4(0.0f));
    t0 = vec_madd(c2, z, t0);
    t1 = vec_madd(c3, w, t1);
    return vec_add(t0, t1);
}

static inline vf4 mat4_point(vf4 c0, vf4 c1, vf4 c2, vf4 c3, vf4 b) {
    vf4 x = vec_splat(b, 0);
    vf4 y = vec_splat(b, 1);
    vf4 z = vec_splat(b, 2);
    vf4 t0 = vec_madd(c0, x, VF4(0.0f));
    vf4 t1 = vec_madd(c1, y, VF4(0.0f));
    t0 = vec_madd(c2, z, t0);
    t1 = vec_add(c3, t1);
    return vec_add(t0, t1);
}

static inline vf4 mat3_vec(vf4 c0, vf4 c1, vf4 c2, vf4 b) {
    vf4 x = vec_splat(b, 0);
    vf4 y = vec_splat(b, 1);
    vf4 z = vec_splat(b, 2);
    vf4 r = vec_madd(c0, x, VF4(0.0f));
    r = vec_madd(c1, y, r);
    return vec_madd(c2, z, r);
}

static inline vf4 negatef4(vf4 x) { return (vf4)vec_xor(vec_sl(vec_splat_u32(-1), vec_splat_u32(-1)), (vu4)x); }

static inline void mat3_rot_x(vf4 r, vf4* c1, vf4* c2) {
    vf4 s, c;
    sincosf4(r, &s, &c);
    vf4 a = vec_sel(VF4(0.0f), c, VM_Y);
    *c1 = vec_sel(a, s, VM_Z);
    vf4 b = vec_sel(VF4(0.0f), negatef4(s), VM_Y);
    *c2 = vec_sel(b, c, VM_Z);
}

static inline void mat3_rot_y(vf4 r, vf4* c0, vf4* c2) {
    vf4 s, c;
    sincosf4(r, &s, &c);
    vf4 a = vec_sel(VF4(0.0f), c, VM_X);
    *c0 = vec_sel(a, negatef4(s), VM_Z);
    vf4 b = vec_sel(VF4(0.0f), s, VM_X);
    *c2 = vec_sel(b, c, VM_Z);
}

static inline void mat3_rot_z(vf4 r, vf4* c0, vf4* c1) {
    vf4 s, c;
    sincosf4(r, &s, &c);
    vf4 a = vec_sel(VF4(0.0f), c, VM_X);
    *c0 = vec_sel(a, s, VM_Y);
    vf4 b = vec_sel(VF4(0.0f), negatef4(s), VM_X);
    *c1 = vec_sel(b, c, VM_Y);
}

static inline vf4 quat_rot_axis(vf4 r, vu4 axis) {
    vf4 s, c;
    vf4 angle = vec_madd(r, VF4(0.5f), VF4(0.0f));
    sincosf4(angle, &s, &c);
    vf4 q = vec_sel(VF4(0.0f), s, axis);
    return vec_sel(q, c, VM_W);
}
static inline vf4 quat_rot_x(vf4 r) { return quat_rot_axis(r, VM_X); }
static inline vf4 quat_rot_y(vf4 r) { return quat_rot_axis(r, VM_Y); }
static inline vf4 quat_rot_z(vf4 r) { return quat_rot_axis(r, VM_Z); }

static inline vf4 quat_mul(vf4 a, vf4 b) {
    vf4 t0 = vec_perm(a, a, VM_YZXW);
    vf4 t1 = vec_perm(b, b, VM_ZXYW);
    vf4 t2 = vec_perm(a, a, VM_ZXYW);
    vf4 t3 = vec_perm(b, b, VM_YZXW);
    vf4 qv = vec_madd(vec_splat(a, 3), b, VF4(0.0f));
    qv = vec_madd(vec_splat(b, 3), a, qv);
    qv = vec_madd(t0, t1, qv);
    qv = vec_nmsub(t2, t3, qv);
    vf4 p = vec_madd(a, b, VF4(0.0f));
    vf4 l = vec_sld(a, a, 12);
    vf4 s = vec_sld(b, b, 12);
    vf4 qw = vec_nmsub(l, s, p);
    vf4 xy = vec_madd(l, s, p);
    qw = vec_sub(qw, vec_sld(xy, xy, 8));
    return vec_sel(qv, qw, VM_W);
}

static inline vf4 quat_rotate(vf4 q, vf4 d) {
    vf4 t0 = vec_perm(q, q, VM_YZXW);
    vf4 t1 = vec_perm(d, d, VM_ZXYW);
    vf4 t2 = vec_perm(q, q, VM_ZXYW);
    vf4 t3 = vec_perm(d, d, VM_YZXW);
    vf4 w = vec_splat(q, 3);
    vf4 qv = vec_madd(w, d, VF4(0.0f));
    qv = vec_madd(t0, t1, qv);
    qv = vec_nmsub(t2, t3, qv);
    vf4 p = vec_madd(q, d, VF4(0.0f));
    vf4 qw = vec_madd(vec_sld(q, q, 4), vec_sld(d, d, 4), p);
    qw = vec_add(vec_sld(p, p, 8), qw);
    t1 = vec_perm(qv, qv, VM_ZXYW);
    t3 = vec_perm(qv, qv, VM_YZXW);
    vf4 r = vec_madd(vec_splat(qw, 0), q, VF4(0.0f));
    r = vec_madd(w, qv, r);
    r = vec_madd(t0, t1, r);
    return vec_nmsub(t2, t3, r);
}

static inline void quat_mat3(vf4 q, vf4* c0, vf4* c1, vf4* c2) {
    vf4 q2 = vec_add(q, q);
    vf4 w = vec_splat(q, 3);
    vf4 y = vec_perm(q, q, VM_YZXW);
    vf4 z = vec_perm(q, q, VM_ZXYW);
    vf4 y2 = vec_perm(q2, q2, VM_YZXW);
    vf4 z2 = vec_perm(q2, q2, VM_ZXYW);
    vf4 t0 = vec_madd(y2, w, VF4(0.0f));
    vf4 t1 = vec_nmsub(y, y2, VF4(1.0f));
    vf4 t2 = vec_madd(y, q2, VF4(0.0f));
    t0 = vec_madd(z, q2, t0);
    t1 = vec_nmsub(z, z2, t1);
    t2 = vec_nmsub(z2, w, t2);
    vf4 t3 = vec_sel(t0, t1, VM_X);
    vf4 t4 = vec_sel(t1, t2, VM_X);
    vf4 t5 = vec_sel(t2, t0, VM_X);
    *c0 = vec_sel(t3, t2, VM_Z);
    *c1 = vec_sel(t4, t0, VM_Z);
    *c2 = vec_sel(t5, t1, VM_Z);
}

static inline vf4 hk_dot3(vf4 a, vf4 b) {
    vf4 m = vec_madd(a, b, VF4(0.0f));
    return vec_add(vec_add(m, vec_sld(m, m, 8)), vec_sld(m, m, 4));
}

static inline vf4 hk_rsqrt(vf4 x) {
    vf4 y = vec_rsqrte(x);
    vf4 h = vec_madd(y, VF4(0.5f), VF4(0.0f));
    vf4 yy = vec_madd(y, y, VF4(0.0f));
    vf4 r = vec_madd(vec_nmsub(x, yy, VF4(1.0f)), h, y);
    return vec_sel(r, VF4(0.0f), vec_cmpeq(VF4(0.0f), x));
}

/* A rotation or transform given by its columns, times a vector (fn_00c8e19c:
 * the inverse rotation transposes the columns first). */
static inline vf4 hk_rot(vf4 c0, vf4 c1, vf4 c2, vf4 b) {
    vf4 o = vec_madd(vec_splat(b, 0), c0, VF4(0.0f));
    o = vec_madd(vec_splat(b, 1), c1, o);
    return vec_madd(vec_splat(b, 2), c2, o);
}

static inline vf4 hk_transform(vf4 c0, vf4 c1, vf4 c2, vf4 t, vf4 b) {
    vf4 o = vec_madd(vec_splat(b, 0), c0, t);
    o = vec_madd(vec_splat(b, 1), c1, o);
    return vec_madd(vec_splat(b, 2), c2, o);
}

static inline vf4 hk_rot_inv(vf4 c0, vf4 c1, vf4 c2, vf4 b) {
    vf4 t0 = vec_mergeh(c0, c2);
    vf4 t1 = vec_mergel(c0, c2);
    vf4 r0 = vec_mergeh(t0, c1);
    vf4 r1 = vec_perm(t0, c1, ((vector unsigned char){8, 9, 10, 11, 20, 21, 22, 23, 12, 13, 14, 15, 0, 0, 0, 0}));
    vf4 r2 = vec_perm(t1, c1, ((vector unsigned char){0, 1, 2, 3, 24, 25, 26, 27, 4, 5, 6, 7, 0, 0, 0, 0}));
    return hk_rot(r0, r1, r2, b);
}

/* A quaternion's rotation of a vector (fn_00c8e110). */
static inline vf4 hk_quat_rot(vf4 q, vf4 d) {
    vf4 w = vec_splat(q, 3);
    vf4 k = vec_madd(w, w, VF4(-0.5f));
    vf4 s = vec_splat(hk_dot3(q, d), 0);
    vf4 c = cross3(q, d);
    vf4 r = vec_madd(d, k, VF4(0.0f));
    r = vec_madd(s, q, r);
    r = vec_madd(w, c, r);
    return vec_add(r, r);
}

/* Havok's quaternion product. */
static inline vf4 hk_quat_mul(vf4 a, vf4 b) {
    vf4 r = cross3(a, b);
    r = vec_madd(b, vec_splat(a, 3), r);
    r = vec_madd(a, vec_splat(b, 3), r);
    vf4 w = vec_sub(vec_madd(a, b, VF4(0.0f)), vec_splat(hk_dot3(a, b), 0));
    return vec_sel(r, w, VM_W);
}

/* vectormath's Matrix4 and its products (fn_00be97a0). */
extern "C++" {
struct vm_vec4 {
    vf4 m;
    inline vm_vec4() {}
    inline vm_vec4(vf4 v) { m = v; }
    inline vm_vec4(const vm_vec4& o) { m = o.m; }
    inline vm_vec4& operator=(const vm_vec4& o) { m = o.m; return *this; }
};
struct vm_mat4 {
    vm_vec4 c0, c1, c2, c3;
    inline vm_mat4() {}
    inline vm_mat4(const vm_mat4& o) { c0 = o.c0; c1 = o.c1; c2 = o.c2; c3 = o.c3; }
    inline vm_mat4(vm_vec4 a, vm_vec4 b, vm_vec4 c, vm_vec4 d) : c0(a), c1(b), c2(c), c3(d) {}
    inline vm_mat4& operator=(const vm_mat4& o) { c0 = o.c0; c1 = o.c1; c2 = o.c2; c3 = o.c3; return *this; }
    inline const vm_vec4 operator*(vm_vec4 b) const { return vm_vec4(mat4_vec(c0.m, c1.m, c2.m, c3.m, b.m)); }
    inline const vm_mat4 operator*(const vm_mat4& b) const { return vm_mat4(*this * b.c0, *this * b.c1, *this * b.c2, *this * b.c3); }
};
/* One element of a vector set: rotated to the end, the new one shifted in,
   rotated back (fn_00819838, fn_00410238). */
static inline vf4 vm_set_x(vf4 v, vf4 x) { vf4 t = vec_sld(v, v, 0); t = vec_sld(t, x, 4); return vec_sld(t, t, 12); }
static inline vf4 vm_set_y(vf4 v, vf4 x) { vf4 t = vec_sld(v, v, 4); t = vec_sld(t, x, 4); return vec_sld(t, t, 8); }
static inline vf4 vm_set_z(vf4 v, vf4 x) { vf4 t = vec_sld(v, v, 8); t = vec_sld(t, x, 4); return vec_sld(t, t, 4); }
/* Three elements and a fourth. */
static inline vf4 vm_set_w(vf4 v, vf4 x) { return vec_sld(vec_sld(v, v, 12), x, 4); }
struct vm_vec3 {
    vf4 m;
    inline vm_vec3() {}
    inline vm_vec3(vf4 v) : m(v) {}
};
/* The matrix of a quaternion, and with a translation (fn_00b15848). */
struct vm_mat3 {
    vm_vec3 c0, c1, c2;
    inline vm_mat3() {}
    inline vm_mat3(vf4 q) { quat_mat3(q, &c0.m, &c1.m, &c2.m); }
    inline vm_mat3(const vm_mat3& o) { c0 = o.c0; c1 = o.c1; c2 = o.c2; }
};
static inline vm_mat4 vm_xform(const vm_mat3& r, vm_vec3 t) {
    return vm_mat4(vm_vec4(vm_set_w(r.c0.m, VF4(0.0f))), vm_vec4(vm_set_w(r.c1.m, VF4(0.0f))), vm_vec4(vm_set_w(r.c2.m, VF4(0.0f))),
                   vm_vec4(vm_set_w(t.m, vsplat(1.0f))));
}
static inline vm_vec4 vm_mulf(vm_vec4 a, vf4 s) { return vm_vec4(vec_madd(a.m, s, VF4(0.0f))); }
static inline vm_mat4 vm_scaled(const vm_mat4& m, vm_vec3 s) {
    return vm_mat4(vm_mulf(m.c0, vec_splat(s.m, 0)), vm_mulf(m.c1, vec_splat(s.m, 1)), vm_mulf(m.c2, vec_splat(s.m, 2)), m.c3);
}
static inline vm_mat4 vm_transposed(const vm_mat4& m) {
    vf4 a = vec_mergeh(m.c0.m, m.c2.m);
    vf4 b = vec_mergeh(m.c1.m, m.c3.m);
    vf4 c = vec_mergel(m.c0.m, m.c2.m);
    vf4 d = vec_mergel(m.c1.m, m.c3.m);
    return vm_mat4(vm_vec4(vec_mergeh(a, b)), vm_vec4(vec_mergel(a, b)), vm_vec4(vec_mergeh(c, d)), vm_vec4(vec_mergel(c, d)));
}
static inline const vm_mat4 vm_identity() {
    return vm_mat4(vm_vec4((vf4){1.0f, 0.0f, 0.0f, 0.0f}), vm_vec4((vf4){0.0f, 1.0f, 0.0f, 0.0f}),
                   vm_vec4((vf4){0.0f, 0.0f, 1.0f, 0.0f}), vm_vec4((vf4){0.0f, 0.0f, 0.0f, 1.0f}));
}
/* A matrix returned by value from a local (fn_0009c870). */
static inline vm_mat4 vm_copy(const vm_mat4& m) {
    vm_mat4 r = m;
    return vm_mat4(r);
}
}

/* The same with the columns read from an object. */
extern "C++" {
struct hk_col {
    vf4 v;
    inline hk_col() {}
    inline hk_col(const hk_col& o) { v = o.v; }
    inline hk_col& operator=(const hk_col& o) { v = o.v; return *this; }
};
/* In place: a vector rotated by itself is read again for each use. */
static inline void hk_quat_rot_to(hk_col& o, const hk_col& q, const hk_col& d) {
    vf4 w = vec_splat(q.v, 3);
    vf4 k = vec_madd(w, w, VF4(-0.5f));
    vf4 s = vec_splat(hk_dot3(q.v, d.v), 0);
    vf4 c = cross3(q.v, d.v);
    vf4 r = vec_madd(d.v, k, VF4(0.0f));
    r = vec_madd(s, q.v, r);
    r = vec_madd(w, c, r);
    o.v = vec_add(r, r);
}
static inline vf4 hk_quat_rot(const hk_col& q, vf4 d) {
    hk_col h;
    h.v = d;
    hk_quat_rot_to(h, q, h);
    return h.v;
}
struct hk_mat3 { hk_col c0, c1, c2; inline hk_mat3() {} inline const hk_col& col(int i) const { return (&c0)[i]; } };
struct hk_mat4 {                    /* copied by reading all four columns first (fn_00c8a0e8) */
    hk_mat3 r;
    hk_col t;
    inline hk_mat4() {}
    inline void copy(const hk_mat4& o) {
        vf4 x0 = (&o.r.c0)[0].v;
        vf4 x1 = (&o.r.c0)[1].v;
        vf4 x2 = (&o.r.c0)[2].v;
        vf4 x3 = (&o.r.c0)[3].v;
        (&r.c0)[0].v = x0;
        (&r.c0)[1].v = x1;
        (&r.c0)[2].v = x2;
        (&r.c0)[3].v = x3;
    }
    inline hk_mat4(const hk_mat4& o) { copy(o); }
    inline hk_mat4& operator=(const hk_mat4& o) { copy(o); return *this; }
};
static inline vf4 hk_rot(const hk_mat3& m, vf4 b) { return hk_rot(m.col(0).v, m.col(1).v, m.col(2).v, b); }
static inline vf4 hk_transform(const hk_mat4& m, vf4 b) { return hk_transform(m.r.col(0).v, m.r.col(1).v, m.r.col(2).v, m.t.v, b); }
static inline vf4 hk_rot_inv(const hk_mat3& m, vf4 b) {
    vf4 c0 = m.col(0).v;
    vf4 c1 = m.col(1).v;
    vf4 c2 = m.col(2).v;
    return hk_rot_inv(c0, c1, c2, b);
}

/* The products write in place, column 2 first; the left side is copied (fn_00cc0594). */
static inline void hk_rot_to(hk_col& o, const hk_mat3& m, const hk_col& b) {
    vf4 x = vec_splat(b.v, 0);
    vf4 y = vec_splat(b.v, 1);
    vf4 z = vec_splat(b.v, 2);
    vf4 r = vec_madd(x, m.col(0).v, VF4(0.0f));
    r = vec_madd(y, m.col(1).v, r);
    r = vec_madd(z, m.col(2).v, r);
    o.v = r;
}
static inline void hk_rot_inv_to(hk_col& o, const hk_mat3& m, const hk_col& b) {
    vf4 c0 = m.col(0).v;
    vf4 c1 = m.col(1).v;
    vf4 c2 = m.col(2).v;
    vf4 t0 = vec_mergeh(c0, c2);
    vf4 t1 = vec_mergel(c0, c2);
    vf4 r1 = vec_perm(t0, c1, ((vector unsigned char){8, 9, 10, 11, 20, 21, 22, 23, 12, 13, 14, 15, 0, 0, 0, 0}));
    vf4 r0 = vec_mergeh(t0, c1);
    vf4 r2 = vec_perm(t1, c1, ((vector unsigned char){0, 1, 2, 3, 24, 25, 26, 27, 4, 5, 6, 7, 0, 0, 0, 0}));
    vf4 x = vec_splat(b.v, 0);
    vf4 y = vec_splat(b.v, 1);
    vf4 z = vec_splat(b.v, 2);
    vf4 r = vec_madd(x, r0, VF4(0.0f));
    r = vec_madd(y, r1, r);
    o.v = vec_madd(z, r2, r);
}
static inline void hk_mat_mul(hk_mat3* o, const hk_mat3& a, const hk_mat3& b) {
    hk_mat3 t(a);
    hk_rot_to((&o->c0)[2], t, b.c2);
    hk_rot_to((&o->c0)[1], t, b.c1);
    hk_rot_to((&o->c0)[0], t, b.c0);
}
/* A matrix assigned column by column (fn_00cc0b8c). */
static inline void hk_mat_set(hk_mat3* o, const hk_mat3& a) {
    (&o->c0)[0].v = (&a.c0)[0].v;
    (&o->c0)[1].v = (&a.c0)[1].v;
    (&o->c0)[2].v = (&a.c0)[2].v;
}
/* Havok's matrix of a quaternion (fn_00c8945c). mx and mz are the masks of
   the first and third element, from the table of masks. */
static inline void hk_set_to(hk_col& o, const vf4& v) { o.v = v; }
static inline void hk_quat_mat(hk_mat3* o, const hk_col& q, vf4 mx_, vf4 mz_) {
    vf4 q2 = vec_add(q.v, q.v);
    vf4 w = vec_splat(q.v, 3);
    vf4 y = vec_perm(q.v, q.v, VM_YZXW);
    vf4 z = vec_perm(q.v, q.v, VM_ZXYW);
    vf4 y2 = vec_perm(q2, q2, VM_YZXW);
    vf4 z2 = vec_perm(q2, q2, VM_ZXYW);
    vf4 one = VF4(1.0f);
    vf4 t0 = vec_madd(y2, w, VF4(0.0f));
    vf4 t2 = vec_madd(y, q2, VF4(0.0f));
    vf4 t1 = vec_nmsub(y, y2, one);
    t1 = vec_nmsub(z, z2, t1);
    t0 = vec_madd(z, q2, t0);
    t2 = vec_nmsub(z2, w, t2);
    vu4 mz = (vu4)mz_;
    vu4 mx = (vu4)mx_;
    vf4 r2 = vec_sel(t2, t0, mx);
    vf4 r0 = vec_sel(t0, t1, mx);
    vf4 r1 = vec_sel(t1, t2, mx);
    vf4 s2 = vec_sel(r2, t1, mz);
    vf4 s0 = vec_sel(r0, t2, mz);
    vf4 s1 = vec_sel(r1, t0, mz);
    hk_set_to((&o->c0)[0], s0);
    hk_set_to((&o->c0)[1], s1);
    hk_set_to((&o->c0)[2], s2);
}
static inline void hk_quat_cols(vf4 q, vf4 mx, vf4 mz, vf4* c0, vf4* c1, vf4* c2) {
    hk_mat3 m;
    hk_col p;
    p.v = q;
    hk_quat_mat(&m, p, mx, mz);
    *c0 = m.c0.v;
    *c1 = m.c1.v;
    *c2 = m.c2.v;
}
static inline void hk_add_to(hk_col* o, const hk_col& x) { o->v = vec_add(o->v, x.v); }
/* A transform's product rotates the translation with the other columns (fn_00c89860). */
static inline void hk_xform_mul(hk_mat4* o, const hk_mat4& a, const hk_mat4& b) {
    hk_mat3 t(a.r);
    hk_rot_to((&o->r.c0)[3], t, b.t);
    hk_rot_to((&o->r.c0)[2], t, b.r.c2);
    hk_rot_to((&o->r.c0)[1], t, b.r.c1);
    hk_rot_to((&o->r.c0)[0], t, b.r.c0);
    hk_add_to(&o->t, a.t);
}
static inline void hk_mat_inv_mul(hk_mat3* o, hk_mat3& a, const hk_mat3& b) {
    hk_mat3 t = a;
    hk_rot_inv_to((&o->c0)[2], t, b.col(2));
    hk_rot_inv_to((&o->c0)[1], t, b.col(1));
    hk_rot_inv_to((&o->c0)[0], t, b.col(0));
}
static inline void hk_xform_inv_mul(hk_mat4* o, hk_mat4& a, const hk_mat4& b) {
    hk_mat_inv_mul(&o->r, a.r, b.r);
    vf4 d = vec_sub(b.t.v, a.t.v);
    o->t.v = hk_rot_inv((&a.r.c0)[0].v, (&a.r.c0)[1].v, (&a.r.c0)[2].v, d);
}
}

/* One element of a vector as Havok reads it: through memory. */
union hk_quad { vf4 v; float f[4]; };
static inline float hk_elem(vf4 v, int n) { hk_quad q; q.v = v; return q.f[n]; }

/* A float in all four elements as Havok makes it: through memory. */
static inline vf4 hk_splat(float x) { hk_quad q; q.f[0] = x; return vec_splat(q.v, 0); }

static inline vf4 hk_float(float x) { hk_quad q; q.f[0] = x; return q.v; }

/* Four floats as one vector, through memory. */
static inline vf4 hk_set4(float x, float y, float z, float w) { hk_quad q; q.f[0] = x; q.f[1] = y; q.f[2] = z; q.f[3] = w; return q.v; }

/* v op= x through a pointer: the target is read again after x is computed. */
static inline void vadd_to(vf4* p, vf4 x) { *p = vec_add(*p, x); }
static inline void vsub_to(vf4* p, vf4 x) { *p = vec_sub(*p, x); }
static inline void vmul_to(vf4* p, vf4 x) { *p = vec_madd(*p, x, VF4(0.0f)); }

/* Havok's bool class: returned through memory. */
struct hkBool { char m_bool; inline hkBool(bool b) { m_bool = b; } };


extern const float hkConst[];
struct hkVector4 { vf4 v; hkVector4() {} hkVector4(const hkVector4& o) : v(o.v) {} hkVector4& operator=(const hkVector4& o) { v = o.v; return *this; }
  void setSub4(const hkVector4& a, const hkVector4& b) { v = vec_sub(a.v, b.v); } void setZero4() { v = (vf4){0.0f,0.0f,0.0f,0.0f}; } void setMin4(const hkVector4& a, const hkVector4& b) { v = vec_min(a.v, b.v); } void setMax4(const hkVector4& a, const hkVector4& b) { v = vec_max(a.v, b.v); }
  void add4(const hkVector4& a) { v = vec_add(v, a.v); } float length3() const { vf4 d = hk_dot3(v, v); union { vf4 v; float f[4]; } r; r.v = vec_madd(hk_rsqrt(d), d, VF4(0.0f)); return r.f[0]; } };
struct hkTransform { hkVector4 c[4]; }; static inline hkVector4& tr3(hkTransform& t) { return t.c[3]; } struct hkAabb { hkVector4 lo, hi; };
template <class T> struct hkArray { T* d; int n; int cap; T& operator[](int i) { return d[i]; } };
struct hkpShape { virtual ~hkpShape(); virtual void a() const; virtual void b() const; virtual void c() const; virtual void e() const; virtual void f() const; virtual void g() const; virtual void getAabb(const hkTransform&, float, hkAabb&) const; int z[2]; int type; };
struct hkpCollidable { const hkpShape* shape; int z[27]; };
struct hkpCollisionInput; struct Coll;
typedef void (*Cast)(const hkpCollidable&, const hkpCollidable&, const hkpCollisionInput&, Coll&, Coll*);
struct Entry { void* create; void* pen; void* closest; Cast cast; void* q; };
struct hkpCollisionDispatcher { char z[416]; u8 types[32][32]; u8 pred[32][32]; Entry entries[256]; Cast getCast(int a, int b) const { return entries[types[a][b]].cast; } };
struct P0 { u64 a[2]; }; struct P1 { u64 a[2]; }; struct P2 { union { u64 a2[2]; struct { float tolerance; }; }; }; struct P3 { u64 a[2]; }; struct P4 { u64 a[2]; }; struct P5 { u64 a[2]; }; struct hkpInputBase : P0, P1, P2, P3, P4, P5 { float& tol() { return this->tolerance; } float tol() const { return this->tolerance; } hkpInputBase& operator=(const hkpInputBase& o) { static_cast<P0&>(*this) = static_cast<const P0&>(o); static_cast<P1&>(*this) = static_cast<const P1&>(o); static_cast<P2&>(*this) = static_cast<const P2&>(o); static_cast<P3&>(*this) = static_cast<const P3&>(o); static_cast<P4&>(*this) = static_cast<const P4&>(o); static_cast<P5&>(*this) = static_cast<const P5&>(o); return *this; } }; struct hkpAabb32Info { hkVector4 lo, hi, scale; };
struct hkpCollisionInput : hkpInputBase { hkpAabb32Info info; };
struct hkpProcessInput : hkpCollisionInput { int w[26]; int config; };
struct hkpLinearCastCollisionInput : hkpCollisionInput { hkVector4 path; float maxPen; float len; int config; hkpLinearCastCollisionInput() : maxPen(hkConst[6]) {} void setPathAndTolerance(const hkVector4& p, float t) { path = p; len = path.length3(); tol() = t; } };
struct hkpWorld { char z[116]; hkpProcessInput* in; int q; hkpCollisionDispatcher* disp; };
struct hkpLinearCastInput { hkVector4 to; float maxPen; float start; };
struct Agent { virtual ~Agent(); virtual void a(); virtual void b(); virtual void c(); virtual void e(); virtual void linearCast(const hkpCollidable&, const hkpCollidable&, const hkpCollisionInput&, Coll&, Coll*); }; struct Det { Agent* agent; hkpCollidable* c; }; struct Phantom { void* vt; int s; hkpWorld* world; int u; hkpCollidable collidable; int z[8]; hkTransform tr; char zz[112]; hkArray<Det> det; };
extern "C" void fn_00e02198(Phantom*, const hkAabb&);
extern "C" void fn_00e6c6a8(Phantom* t, const hkTransform& xf, const hkpLinearCastInput& input, Coll& cast, Coll* start) {
  const hkVector4& position = xf.c[3]; hkTransform& tr = t->tr; tr.c[0] = xf.c[0]; tr.c[1] = xf.c[1]; tr.c[2] = xf.c[2]; tr.c[3] = xf.c[3];
  hkAabb aabb;
  hkVector4 path;
  
  { float half = t->world->in->tol() * 0.5f; (&t->collidable)->shape->getAabb(tr, half + input.start, aabb);
    path.setSub4(input.to, position);
    hkVector4 zero; zero.setZero4(); hkVector4 mn; mn.setMin4(path, zero); hkVector4 mx; mx.setMax4(path, zero);
    aabb.lo.add4(mn); aabb.hi.add4(mx); }
  fn_00e02198(t, aabb);
  hkpLinearCastCollisionInput lin;
  const hkpProcessInput& in = *t->world->in; static_cast<hkpCollisionInput&>(lin) = in; lin.config = in.config; lin.setPathAndTolerance(path, input.start); lin.maxPen = input.maxPen;
  
  hkArray<Det>& det = t->det; for (int i = det.n - 1; i >= 0; i--) { Det& d = det[i]; d.agent->linearCast(t->collidable, *d.c, lin, cast, start); }
}
// as .fn_00e6c6a8 00e6c6a8
