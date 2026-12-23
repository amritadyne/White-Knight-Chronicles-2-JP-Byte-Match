P1='((vector unsigned char){8, 9, 10, 11, 20, 21, 22, 23, 12, 13, 14, 15, 0, 0, 0, 0})'
P2='((vector unsigned char){0, 1, 2, 3, 24, 25, 26, 27, 4, 5, 6, 7, 0, 0, 0, 0})'
def gen(R):
    t='#include "wkc2_vmath.h"\n'
    m=R(['m.col(%d).v','m.c%d.v','(&m.c0)[%d].v'])
    regs=R([0,1,2])
    pre=''
    c=[m%i for i in range(3)]
    if regs==1:
        pre=''.join('vf4 c%d = %s; '%(i,c[i]) for i in R([(0,1,2),(2,1,0),(0,2,1)])); c=['c0','c1','c2']
    elif regs==2:
        pre='const hk_col& k0 = %s; const hk_col& k1 = %s; const hk_col& k2 = %s; '%tuple(x[:-2] for x in c); c=['k0.v','k1.v','k2.v']
    st=['vf4 t0 = vec_mergeh(%s, %s);'%(c[0],c[2]),'vf4 t1 = vec_mergel(%s, %s);'%(c[0],c[2]),'vf4 r0 = vec_mergeh(t0, %s);'%c[1],'vf4 r1 = vec_perm(t0, %s, %s);'%(c[1],P1),'vf4 r2 = vec_perm(t1, %s, %s);'%(c[1],P2)]
    o=R([(0,1,2,3,4),(0,2,1,3,4),(0,2,3,1,4),(0,1,3,2,4),(0,1,3,4,2)])
    body=pre+' '.join(st[i] for i in o)
    b=R(['vf4 b = b_.v; ',''])
    bn='b' if b else 'b_.v'
    if R([0,1]): b,body='',b+body
    e=R(range(3))
    xyz=b+'vf4 x = vec_splat(%s, 0); vf4 y = vec_splat(%s, 1); vf4 z = vec_splat(%s, 2);'%(bn,bn,bn)
    mm=R(['vf4 r = vec_madd(x, r0, VF4(0.0f)); r = vec_madd(y, r1, r); r = vec_madd(z, r2, r);','vf4 r = vec_madd(r0, x, VF4(0.0f)); r = vec_madd(r1, y, r); r = vec_madd(r2, z, r);'])
    if e==0: body=body+' '+xyz+' '+mm+' o.v = r;'
    elif e==1: body=xyz+' '+body+' '+mm+' o.v = r;'
    else: body=body+' '+b+'o.v = hk_rot(r0, r1, r2, %s);'%bn
    t+='static inline void inv(hk_col& o, const hk_mat3& m, const hk_col& b_) { %s }\n'%body
    cp=R(['hk_mat3 t(a);','hk_mat3 t = a;','hk_mat3 t; t = a;','hk_mat3 t; (&t.c0)[0] = (&a.c0)[0]; (&t.c0)[1] = (&a.c0)[1]; (&t.c0)[2] = (&a.c0)[2];','hk_mat3 t; t.c0 = (&a.c0)[0]; t.c1 = (&a.c0)[1]; t.c2 = (&a.c0)[2];','hk_mat3 t; t.c0 = a.col(0); t.c1 = a.col(1); t.c2 = a.col(2);'])
    pt=R(['const hk_mat3& a','const hk_mat3* a_','hk_mat3& a'])
    if '*' in pt: cp=cp.replace('a.c0','a_->c0').replace('a.col','a_->col').replace('(a)','(*a_)').replace('= a;','= *a_;')
    ot=R(['(&o->c0)[%d]','o->c%d'])
    bt=R(['b.c%d','(&b.c0)[%d]','b.col(%d)'])
    t+='extern "C" void fn_00cc0464(hk_mat3* o, %s, const hk_mat3& b) { %s %s }\n'%(pt,cp,' '.join('inv(%s, t, %s);'%(ot%i,bt%i) for i in (2,1,0)))
    return t
