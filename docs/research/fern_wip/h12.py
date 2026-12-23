import hdr; from hdr import *
L=[]
for q in ('hk_mat4& a','hk_mat4* a_'):
  for d in ('vec_sub(b.t.v, a.t.v)','d.v'):
    for tg in ('o->t.v','(&o->r.c0)[3].v'):
      for cs in ('a.r.c0.v, a.r.c1.v, a.r.c2.v','(&a.r.c0)[0].v, (&a.r.c0)[1].v, (&a.r.c0)[2].v','a.r.col(0).v, a.r.col(1).v, a.r.col(2).v'):
        b='hk_mat_inv_mul(&o->r, a.r, b.r); '+('hk_col d; d.v = vec_sub(b.t.v, a.t.v); ' if d=='d.v' else '')+'%s = hk_rot_inv(%s, %s);'%(tg,cs,d)
        if '*' in q: b=b.replace('a.r','a_->r').replace('a.t','a_->t')
        L.append('void fn_00c89c3c(hk_mat4* o, %s, const hk_mat4& b) { %s }'%(q,b))
for i,b in enumerate(L): print(i,end=' '); run({'':[]},{0xc89c3c:b})
P=['struct T : hk_mat4 { inline T() {} inline T(const hk_mat4& o) { r = o.r; t = o.t; } };\n','struct T : hk_mat4 { inline T() {} inline T(const hk_mat4& o) { r.c0 = o.r.c0; r.c1 = o.r.c1; r.c2 = o.r.c2; t = o.t; } };\n',
'struct T : hk_mat4 { inline T() {} inline T(const hk_mat4& o) { (&r.c0)[0] = (&o.r.c0)[0]; (&r.c0)[1] = (&o.r.c0)[1]; (&r.c0)[2] = (&o.r.c0)[2]; (&r.c0)[3] = (&o.r.c0)[3]; } };\n']
for i,p in enumerate(P):
    for c in ('T t(*o);','T t = *o;','T t; t = T(*o);'):
        print('ip',i,c,end=' '); run({'':[]},{0xc8a0e8:p+'void fn_00c8a0e8(hk_mat4* o, const hk_mat4& b) { %s hk_xform_mul(o, t, b); }'%c})
