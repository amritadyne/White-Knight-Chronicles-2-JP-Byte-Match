from hdr import *
src=open('build/try/ke/mm2.cpp').read(); i=src.index('struct HV'); base=src[i:src.index('static inline void mul')]
X='void fn_00cc0594(M3* o, const M3& a, const M3& b) { M3 t(a); %s }'
O=lambda f: ' '.join('%s.rot(t, b.c%d);'%(f%i,i) for i in (2,1,0))
rr=lambda f: ' '.join('{ HV r; r.rot(t, b.c%d); %s = r; }'%(i,f%i) for i in (2,1,0))
L={'col':X%O('o->col(%d)'),'dot':X%O('o->c%d'),'idx':X%O('(&o->c0)[%d]'),'cast':X%O('((HV*)o)[%d]'),'cast2':X%O('(*(HV*)((char*)o + %d * 16))'),
'loop':X%'for (int i = 2; i >= 0; i--) o->col(i).rot(t, b.col(i));','rcol':X%rr('o->col(%d)'),'rdot':X%rr('o->c%d'),
'vp':X.replace('M3* o','vf4* o')%O('((HV*)o)[%d]'),'ptr':X%('HV* p = &o->c0; '+O('p[%d]')),'ptr2':X%('HV* p = (HV*)o; '+' '.join('p[%d].v = hk_rot(t.c0.v, t.c1.v, t.c2.v, b.c%d.v);'%(i,i) for i in (2,1,0))),
'vec':X%' '.join('((vf4*)o)[%d] = hk_rot(t.c0.v, t.c1.v, t.c2.v, b.c%d.v);'%(i,i) for i in (2,1,0)),
'arr':'struct A3 { HV c[3]; };\n'+X.replace('M3* o','A3* o')%O('o->c[%d]'),
'arrf':'struct A3 { HV c[3]; inline HV& col(int i) { return c[i]; } };\n'+X.replace('M3* o','A3* o')%O('o->col(%d)'),
'arrall':'struct A3 { HV c[3]; };\n'+X.replace('M3* o','A3* o')%' '.join('o->c[%d].v = hk_rot(t.c0.v, t.c1.v, t.c2.v, b.c%d.v);'%(i,i) for i in (2,1,0)),
'set':'static inline void st(vf4* p, int i, vf4 v) { p[i] = v; }\n'+X%' '.join('st((vf4*)o, %d, hk_rot(t.c0.v, t.c1.v, t.c2.v, b.c%d.v));'%(i,i) for i in (2,1,0)),
'stl':X%' '.join('vec_st(hk_rot(t.c0.v, t.c1.v, t.c2.v, b.c%d.v), %d, (vf4*)o);'%(i,16*i) for i in (2,1,0)),
'stl2':X%' '.join('vec_st(hk_rot(t.c0.v, t.c1.v, t.c2.v, b.c%d.v), 0, (vf4*)o + %d);'%(i,i) for i in (2,1,0)),
'int':X.replace('M3* o','u32 o')%O('((M3*)o)->col(%d)'),
}
for k,b in L.items(): print(k,end=' ');run({'':[]},{0xcc0594:base+b})
