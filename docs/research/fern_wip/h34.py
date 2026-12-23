from h33 import *
x=open('build/try/ke/ed.cpp').read(); T={}
for i,(p,m) in enumerate([('vf4 v = a1->p.v; a2->p.v = v;','(&a2->p)[1].v = vec_madd(v, vec_splat(a1->p.v, 3), a0->f_e0.v);'),('hk_col v = a1->p; a2->p = v;','(&a2->p)[1].v = vec_madd(v.v, vec_splat(a1->p.v, 3), a0->f_e0.v);'),('a2->p = a1->p;','(&a2->p)[1].v = vec_madd(a2->p.v, vec_splat(a1->p.v, 3), a0->f_e0.v);'),('a2->p = a1->p;','(&a2->p)[1].v = vec_madd(a1->p.v, vec_splat(((vec*)a1)[0], 3), a0->f_e0.v);'),('a2->p = a1->p;','smf(&(&a2->p)[1], a0->f_e0, a2->p, a1->p);'),('a2->p = a1->p;','float w = ((float*)a1)[3]; (&a2->p)[1].v = vec_madd(a1->p.v, vec_splat(a1->p.v, 3), a0->f_e0.v);'),
 ('vf4 v = a1->p.v; a2->p.v = v;','hk_col h; h = a1->p; (&a2->p)[1].v = vec_madd(v, vec_splat(h.v, 3), a0->f_e0.v);')]):
    T[str(i)]=x.replace('a2->p = a1->p;',p).replace('smf(&(&a2->p)[1], a0->f_e0, a1->p, a1->p);',m)
    T[str(i)+'s']=T[str(i)].replace('a2->d = ((float*)a1)[3]; '+p,p.split(';')[0]+'; a2->d = ((float*)a1)[3]; '+';'.join(p.split(';')[1:]))
go(0xe9ed44,T)
a=0xf05b44
H2=H+'struct A { int f_0; float f_4; char p[24]; hk_col f_20; };\nvoid fn_00cc0324(void*, float, vf4);\n'
print(open('include/wkc2_vmath.h').read().split('hk_float')[1][:200])
T={}
for i,b in enumerate(['float o = a->f_4; a->f_4 = f; float r = f / o; fn_00cc0324(&a->f_20, r, hk_float(r));','float r = f / a->f_4; a->f_4 = f; fn_00cc0324(&a->f_20, r, hk_float(r));','f /= a->f_4;','float o = a->f_4; a->f_4 = f; f /= o; fn_00cc0324(&a->f_20, f, hk_float(f));','float o = a->f_4; a->f_4 = f; f = f / o; union { float x; vf4 v; } u; u.x = f; fn_00cc0324(&a->f_20, f, u.v);','float o = a->f_4; a->f_4 = f; union { float x; vf4 v; } u; u.x = f / o; fn_00cc0324(&a->f_20, u.x, u.v);','float o = a->f_4; a->f_4 = f; union { float x; vf4 v; } u; u.x = f / o; fn_00cc0324(&a->f_20, f / o, u.v);']):
    T[str(i)]=H2+'void fn_00f05b44(A* a, float f) { '+b+' }\n}\n'
    T[str(i)+'v']=T[str(i)].replace('fn_00cc0324(void*, float, vf4)','fn_00cc0324(void*, vf4)').replace('f_20, r, ','f_20, ').replace('f_20, f, ','f_20, ').replace('f_20, u.x, ','f_20, ').replace('f_20, f / o, ','f_20, ')
go(a,T)
