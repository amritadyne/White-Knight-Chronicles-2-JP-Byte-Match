import hdr; from hdr import *
P0='''static inline void xm(hk_mat4* o, const hk_mat4& a, const hk_mat4& b) { hk_mat3 t(a.r); %s }
void fn_00c89860(hk_mat4* o, const hk_mat4& a, const hk_mat4& b) { xm(o, a, b); }'''
r=lambda f,g:' '.join('hk_rot_to(%s, t, %s);'%(f(i),g(i)) for i in (3,2,1,0))
fs={'ix':lambda i:'(&o->r.c0)[%d]'%i,'m':lambda i:'o->t' if i==3 else '(&o->r.c0)[%d]'%i,'d':lambda i:'o->t' if i==3 else 'o->r.c%d'%i}
gs={'ix':lambda i:'(&b.r.c0)[%d]'%i,'m':lambda i:'b.t' if i==3 else 'b.r.c%d'%i,'c':lambda i:'b.t' if i==3 else 'b.r.col(%d)'%i}
ad={'a':'vadd_to(&o->t.v, a.t.v);','b':'o->t.v = vec_add(o->t.v, a.t.v);','c':'(&o->r.c0)[3].v = vec_add((&o->r.c0)[3].v, a.t.v);'}
for i,f in fs.items():
  for j,g in gs.items():
    for k,h in ad.items(): print(i,j,k,end=' '); run({'':[]},{0xc89860:P0%(r(f,g)+' '+h)})
