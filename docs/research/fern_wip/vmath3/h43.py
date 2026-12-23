from h33 import *
P='''static inline vf4 spl(const float& x) { return vec_splat(vec_ld(0, &x), 0); }
struct V3 { vf4 m; inline V3() {} inline V3(vf4 v) : m(v) {} };
static inline vm_vec4 v4(V3 a, float w) { return vm_vec4(vec_sld(vec_sld(a.m, a.m, 12), WW, 4)); }
static inline vm_vec4 v40(V3 a) { return vm_vec4(vec_sld(vec_sld(a.m, a.m, 12), VF4(0.0f), 4)); }
struct M3 { V3 c0, c1, c2; inline M3() {} inline M3(vf4 q) { quat_mat3(q, &c0.m, &c1.m, &c2.m); } inline M3(const M3& o) { c0 = o.c0; c1 = o.c1; c2 = o.c2; } };
static inline vm_vec4 mulf(vm_vec4 a, vf4 s) { return vm_vec4(vec_madd(a.m, s, VF4(0.0f))); }
static inline vm_mat4 app(const vm_mat4& m, V3 s) { return vm_mat4(mulf(m.c0, vec_splat(s.m, 0)), mulf(m.c1, vec_splat(s.m, 1)), mulf(m.c2, vec_splat(s.m, 2)), m.c3); }
static inline vm_mat4 m4(const M3& r, V3 t) { return vm_mat4(v40(r.c0), v40(r.c1), v40(r.c2), v4(t, 1.0f)); }
struct N { char p[48]; V3 s; vf4 q; V3 t; vm_mat4 w; };
'''
B={'a':'vm_mat4 m = app(m4(M3(n->q), n->t), n->s); if (p) n->w = p->w * m; else n->w = m;',
'b':'M3 r(n->q); vm_mat4 m = m4(r, n->t); m = app(m, n->s); if (p) n->w = p->w * m; else n->w = m;',
'c':'V3 s = n->s; V3 t = n->t; vm_mat4 m = app(m4(M3(n->q), t), s); if (p) n->w = p->w * m; else n->w = m;',
'd':'M3 r(n->q); vm_mat4 m(v40(r.c0), v40(r.c1), v40(r.c2), v4(n->t, 1.0f)); m.c0 = mulf(m.c0, vec_splat(n->s.m, 0)); m.c1 = mulf(m.c1, vec_splat(n->s.m, 1)); m.c2 = mulf(m.c2, vec_splat(n->s.m, 2)); if (p) n->w = p->w * m; else n->w = m;',
'e':'vm_mat4 m = app(m4(M3(n->q), n->t), n->s); if (p) { vm_mat4 r = p->w * m; n->w = r; } else { n->w = m; }',
'f':'V3 s = n->s; vf4 q = n->q; V3 t = n->t; vm_mat4 m = app(m4(M3(q), t), s); if (p) n->w = p->w * m; else n->w = m;'}
T={}
for wn,w in {'v':'vsplat(w)','s':'VF4(1.0f)'}.items():
    for bn,b in B.items(): T[wn+bn]=H+'}\n'+P.replace('WW',w)+'extern "C" {\nvoid fn_00b15848(N* n, N* p) { '+b+' }\n}\n'
if __name__=='__main__':
    r=go(0xb15848,T,12)
