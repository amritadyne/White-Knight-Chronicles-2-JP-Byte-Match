from h33 import *
from h43 import P as PP
PM=PP.replace('WW','vsplat(w)')
ZB='(vector unsigned char){8,9,10,11,20,21,22,23,12,13,14,15,0,1,2,3}'; XC='(vector unsigned char){0,1,2,3,24,25,26,27,4,5,6,7,0,1,2,3}'
REC='static inline vf4 rcp(vf4 a) { vf4 e = vec_re(a); return vec_madd(vec_nmsub(a, e, VF4(1.0f)), e, e); }\n' 
NEG='static inline vf4 neg(vf4 a) { return vec_xor(a, (vf4)vec_sl((vu4)vec_splat_s32(-1), (vu4)vec_splat_s32(-1))); }\n'
CLS='''struct T3 { V3 c0, c1, c2, c3; inline T3() {} inline T3(const T3& o) { c0 = o.c0; c1 = o.c1; c2 = o.c2; c3 = o.c3; } };
static inline T3 inv(const T3& t) { T3 r;
 vf4 t2 = cross3(t.c0.m, t.c1.m); vf4 t0 = cross3(t.c1.m, t.c2.m); vf4 t1 = cross3(t.c2.m, t.c0.m);
 vf4 i3 = neg(t.c3.m);
 vf4 d = dot3(t2, t.c2.m); d = vec_splat(d, 0); vf4 id = rcp(d);
 vf4 t3 = vec_mergeh(t0, t2); vf4 t4 = vec_mergel(t0, t2);
 vf4 i0 = vec_mergeh(t3, t1); vf4 x = vec_splat(i3, 0);
 vf4 i1 = vec_perm(t3, t1, ZB); vf4 i2 = vec_perm(t4, t1, XC);
 vf4 y = vec_splat(i3, 1); vf4 z = vec_splat(i3, 2);
 i3 = vec_madd(i0, x, VF4(0.0f)); i3 = vec_madd(i1, y, i3); i3 = vec_madd(i2, z, i3);
 i0 = vec_madd(i0, id, VF4(0.0f)); i1 = vec_madd(i1, id, VF4(0.0f)); i2 = vec_madd(i2, id, VF4(0.0f)); i3 = vec_madd(i3, id, VF4(0.0f));
 r.c0.m = i0; r.c1.m = i1; r.c2.m = i2; r.c3.m = i3; return r; }
static inline vm_mat4 mt(const T3& t) { return vm_mat4(v40(t.c0), v40(t.c1), v40(t.c2), v4(t.c3, 1.0f)); }
static inline V3 xyz(vm_vec4 v) { return V3(v.m); }
struct NW { char p[96]; vm_mat4 w; };
struct NT { char p[96]; T3 w; };
'''.replace('ZB',ZB).replace('XC',XC)
T={}
for sn,sg in {'v':'vm_mat4 F(NW* n)','o':'void F(vm_mat4* o, NW* n)'}.items():
  for bn,b in {'a':'T3 t; t.c0 = xyz(n->w.c0); t.c1 = xyz(n->w.c1); t.c2 = xyz(n->w.c2); t.c3 = xyz(n->w.c3); RR mt(inv(t));','b':'RR mt(inv(*(T3*)&n->w));','c':'T3 t = inv(*(T3*)&n->w); RR mt(t);','d':'vm_mat4 m = n->w; T3 t; t.c0 = xyz(m.c0); t.c1 = xyz(m.c1); t.c2 = xyz(m.c2); t.c3 = xyz(m.c3); RR mt(inv(t));'}.items():
    b=b.replace('RR','return' if sn=='v' else '*o =')
    T[sn+bn]=H+'}\n'+PM+REC+NEG+CLS+'extern "C" {\n'+sg.replace('F(','fn_00b65280(')+' { '+b+' }\n}\n'
if __name__=='__main__':
    go(0xb65280,T,8); open('build/try/ke/b6.cpp','w').write(T['va'])
