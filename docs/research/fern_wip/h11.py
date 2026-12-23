import hdr; from hdr import *
run({'':[]},{0xc89860:'void fn_00c89860(hk_mat4* o, const hk_mat4& a, const hk_mat4& b) { hk_xform_mul(o, a, b); }'})
print('--- in place')
for c in ('hk_mat4 t = *o;','hk_mat4 t(*o);','hk_mat4 t; t = *o;'):
    run({'':[]},{0xc8a0e8:'void fn_00c8a0e8(hk_mat4* o, const hk_mat4& b) { %s hk_xform_mul(o, t, b); }'%c})
print('--- inverse')
I=['hk_mat3 t = a.r; hk_rot_inv_to(o->t, t, d);','o->t.v = hk_rot_inv(a.r, d.v);','hk_rot_inv_to(o->t, a.r, d);','hk_rot_inv_to((&o->r.c0)[3], a.r, d);','hk_rot_inv_to(*(&o->t), a.r, d);']
D=['hk_col d; d.v = vec_sub(b.t.v, a.t.v);','hk_col d = b.t; d.v = vec_sub(d.v, a.t.v);']
for d in D:
  for i in I:
    for q in ('hk_mat4& a','hk_mat4* a_'):
      for order in (0,1):
        s=['hk_mat_inv_mul(&o->r, a.r, b.r);',d+' '+i]
        if order: s=[d,s[0],i]
        b=' '.join(s)
        if '*' in q: b=b.replace('a.r','a_->r').replace('a.t','a_->t')
        print(D.index(d),I.index(i),q,order,end=' '); run({'':[]},{0xc89c3c:'void fn_00c89c3c(hk_mat4* o, %s, const hk_mat4& b) { %s }'%(q,b)})
