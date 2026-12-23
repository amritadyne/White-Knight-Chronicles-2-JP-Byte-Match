import hdr; from hdr import *
run({'':[]},{0xc89c3c:'void fn_00c89c3c(hk_mat4* o, hk_mat4& a, const hk_mat4& b) { hk_xform_inv_mul(o, a, b); }'})
import itertools
C={'p':'(&o->c0)[%d] = (&r.c0)[%d];','v':'(&o->c0)[%d].v = (&r.c0)[%d].v;','c':'(&o->c0)[%d] = r.col(%d);','d':'(&o->c0)[%d] = r.c%d;','e':'o->c%d = r.c%d;'}
for k,c in C.items():
    for od in ((0,1,2),(2,1,0),(1,0,2),(0,2,1)):
        for w in range(4):
            cp=' '.join(c%(i,i) for i in od)
            if w==0: b='void fn_00cc0b8c(hk_mat3* o, const hk_mat3& b) { hk_mat3 r; hk_mat_mul(&r, *o, b); %s }'%cp
            elif w==1: b='static inline void cp(hk_mat3* o, const hk_mat3& r) { %s }\nvoid fn_00cc0b8c(hk_mat3* o, const hk_mat3& b) { hk_mat3 r; hk_mat_mul(&r, *o, b); cp(o, r); }'%cp.replace('r.col','r.col')
            elif w==2: b='void fn_00cc0b8c(hk_mat3* o, const hk_mat3& b) { hk_mat3 r; hk_mat3* q = o; hk_mat_mul(&r, *q, b); %s }'%cp
            else: b='struct A3 { hk_col c[3]; };\nvoid fn_00cc0b8c(hk_mat3* o, const hk_mat3& b) { hk_mat3 r; hk_mat_mul(&r, *o, b); %s }'%' '.join('((A3*)o)->c[%d] = ((A3*)&r)->c[%d];'%(i,i) for i in od)
            print(k,od,w,end=' '); run({'':[]},{0xcc0b8c:b})
