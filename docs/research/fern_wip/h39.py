from h33 import *
A='struct B { char p[240]; hk_mat4 xf; inline const hk_mat4& t() const { return xf; } };\nstruct C { char p[24]; B* a; B* b; char q[16]; hk_col pa; hk_col pb; float len; };\nvoid fn_00c8dfb4(hk_col* o, const hk_mat4& t, const hk_col& p);\n'
LN={'a':'static inline float ln(const hk_col& v) { vf4 d = hk_dot3(v.v, v.v); vf4 r = vec_madd(hk_rsqrt(d), d, VF4(0.0f)); return vec_extract(r, 0); }\n',
'b':'static inline float ln(const hk_col& v) { vf4 d = hk_dot3(v.v, v.v); hk_col r; r.v = vec_madd(hk_rsqrt(d), d, VF4(0.0f)); return *(float*)&r; }\n',
'c':'static inline float ln(const hk_col& v) { hk_quad r; vf4 d = hk_dot3(v.v, v.v); r.v = vec_madd(hk_rsqrt(d), d, VF4(0.0f)); return r.f[0]; }\n',
'd':'static inline float ln(const hk_col& v) { hk_quad r; vf4 d = hk_dot3(v.v, v.v); r.v = vec_madd(d, hk_rsqrt(d), VF4(0.0f)); return r.f[0]; }\n'}
T={}
for ln,l in LN.items():
  for i,c in enumerate(['fn_00c8dfb4(&x, c->a->xf, p); fn_00c8dfb4(&y, c->b->xf, q);','const hk_mat4& ta = c->a->xf; const hk_mat4& tb = c->b->xf; fn_00c8dfb4(&x, ta, p); fn_00c8dfb4(&y, tb, q);','B* a = c->a; B* b = c->b; fn_00c8dfb4(&x, a->xf, p); fn_00c8dfb4(&y, b->xf, q);','const hk_mat4& ta = c->a->t(); const hk_mat4& tb = c->b->t(); fn_00c8dfb4(&x, ta, p); fn_00c8dfb4(&y, tb, q);']):
    for j,s in enumerate(['c->pa = p; c->pb = q;','c->pa.v = p.v; c->pb.v = q.v;']):
      for k,d in enumerate(['hk_col d; d.v = vec_sub(x.v, y.v); c->len = ln(d);','x.v = vec_sub(x.v, y.v); c->len = ln(x);']):
        for m in range(3):
          b=[f'{s} hk_col x, y; {c} {d}',f'hk_col x, y; {c.split("fn_")[0]} {s} fn_{"fn_".join(c.split("fn_")[1:])} {d}',f'{s} hk_col x; hk_col y; {c} {d}'][m]
          T[f'{ln}{i}{j}{k}{m}']=H+A+l+'void fn_00f290a4(C* c, const hk_col& p, const hk_col& q) { '+b+' }\n}\n'
go(0xf290a4,T,5)
