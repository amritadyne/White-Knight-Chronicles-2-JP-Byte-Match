import hdr; from hdr import *
run({'':[]},{0xc89860:'void fn_00c89860(hk_mat4* o, const hk_mat4& a, const hk_mat4& b) { hk_xform_mul(o, a, b); }'})
run({'':[]},{0xc89c3c:'void fn_00c89c3c(hk_mat4* o, hk_mat4& a, const hk_mat4& b) { hk_xform_inv_mul(o, a, b); }'})
for c in ('hk_mat4 t = *o;','hk_mat4 t(*o);','hk_mat4 t; t = *o;'):
    run({'':[]},{0xc8a0e8:'void fn_00c8a0e8(hk_mat4* o, const hk_mat4& b) { %s hk_xform_mul(o, t, b); }'%c})
for c in ('hk_mat3 r; hk_mat_mul(&r, *o, b); *o = r;','hk_mat3 r; hk_mat_mul(&r, *o, b); o->c0 = r.c0; o->c1 = r.c1; o->c2 = r.c2;','hk_mat3 r; hk_mat_mul(&r, *o, b); vf4 x0 = (&r.c0)[0].v, x1 = (&r.c0)[1].v, x2 = (&r.c0)[2].v; (&o->c0)[0].v = x0; (&o->c0)[1].v = x1; (&o->c0)[2].v = x2;',
'hk_mat3 r; hk_mat_mul(&r, *o, b); (&o->c0)[0] = (&r.c0)[0]; (&o->c0)[1] = (&r.c0)[1]; (&o->c0)[2] = (&r.c0)[2];','hk_mat3 r; hk_mat_mul(&r, *o, b); (&o->c0)[0] = r.col(0); (&o->c0)[1] = r.col(1); (&o->c0)[2] = r.col(2);'):
    run({'':[]},{0xcc0b8c:'void fn_00cc0b8c(hk_mat3* o, const hk_mat3& b) { %s }'%c})
