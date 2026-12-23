from h26 import *
H='#include "wkc2.h"\nextern "C" {\n#include "wkc2_vmath.h"\n'+G+'struct S { char p[32]; hk_mat3 a; hk_mat3 b; };\nstruct X { char p[32]; hk_mat4 a; hk_mat4 b; };\nstruct V { char p[32]; vec a[3]; vec b[3]; };\nstruct B { hk_mat3 r; };\n'
T={}
im0='static inline void im(hk_mat3* o, hk_mat3& a, const hk_mat3& b) { hk_mat3 t = a; %s }\n'
rots={'to':['hk_rot_inv_to((&o->c0)[%d], t, b.col(%d));'%(i,i) for i in (2,1,0)],
'val':['(&o->c0)[%d].v = hk_rot_inv(t.c0.v, t.col(1).v, t.col(2).v, b.c%d.v);'%(i,i) for i in (2,1,0)],
'ent':['(&o->c0)[%d].v = hk_rot_inv(t.c0.v, t.c1.v, t.c2.v, b.c%d.v);'%(i,i) for i in (2,1,0)],
'vec':['((vec*)o)[%d] = hk_rot_inv(t.c0.v, t.col(1).v, t.col(2).v, b.c%d.v);'%(i,i) for i in (2,1,0)],
'fld':['FIELD(vec, o, %d) = hk_rot_inv(t.c0.v, FIELD(vec, (char*)&t.c0 + 16, 0), FIELD(vec, (char*)&t.c0 + 32, 0), b.c%d.v);'%(16*i,i) for i in (2,1,0)]}
rset={'n':'r.c0.v = p; r.c1.v = q; r.c2.v = cross3(p, q);','nn':'r.c0.v = p; r.c1.v = q; r.c2.v = cross3(r.c0.v, r.c1.v);','i':'(&r.c0)[0].v = p; (&r.c0)[1].v = q; (&r.c0)[2].v = cross3(p, q);'}
obj={'char':('char* o','(hk_mat3*)(o + 32)','(hk_mat3*)(o + 80)'),'S':('S* o','&o->a','&o->b'),'Sr':('S& o','&o.a','&o.b'),'V':('V* o','(hk_mat3*)o->a','(hk_mat3*)o->b'),'u32':('u32 o','(hk_mat3*)(o + 32)','(hk_mat3*)(o + 80)'),'Sc':('S* o','(hk_mat3*)((char*)o + 32)','(hk_mat3*)((char*)o + 80)')}
par={'r':('hk_mat3& a, hk_mat3& b','a','b'),'p':('hk_mat3* a, hk_mat3* b','*a','*b'),'c':('const hk_mat3& a_, const hk_mat3& b_','(hk_mat3&)a_','(hk_mat3&)b_')}
for (rn,ro),(sn,s),(on,ob_),(pn,p) in itertools.product(rots.items(),rset.items(),obj.items(),par.items()):
    T[f'{rn} {sn} {on} {pn}']=H+im0%' '.join(ro)+f'void fn_00e609b4({ob_[0]}, {p[0]}, const hk_col& x, const hk_col& y) {{ hk_mat3 r; vf4 p = nr(x.v), q = nr(y.v); {s} im({ob_[1]}, {p[1]}, r); im({ob_[2]}, {p[2]}, r); }}\n}}\n'
r=E3(0xe609b4,T); print(len(r))
for z in r[:12]: print(z)
