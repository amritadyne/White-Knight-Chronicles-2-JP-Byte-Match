from h18 import *
T={}
cps={'imp':'hk_mat3 t = a;','nv':'hk_mat3 t; t.c0.v = a.c0.v; t.c1.v = a.c1.v; t.c2.v = a.c2.v;','iv':'hk_mat3 t; hk_mat_set(&t, a);','x':'vf4 x0 = a.c0.v, x1 = a.c1.v, x2 = a.c2.v; hk_mat3 t; t.c0.v = x0; t.c1.v = x1; t.c2.v = x2;'}
for (cn,cp),r0,r12,inp,b,w,cr in itertools.product(cps.items(),(0,1),(0,1),(0,1),itertools.product((0,1),repeat=3),((0,0,0),(1,1,1),(0,1,0)),(0,1)):
    a3='%s.v, %s.v, %s.v'%(rf('t',0,r0),rf('t',1,r12),rf('t',2,r12))
    if inp:
        rot=' '.join('ro((&o->c0)[%d], t, %s);'%(i,rf('b',i,b[i])) for i in (2,1,0))
        h='static inline void ro(hk_col& o, const hk_mat3& t, const hk_col& b) { vf4 x0 = %s.v, x1 = %s.v, x2 = %s.v; o.v = hk_rot_inv(x0, x1, x2, b.v); }\n'%(rf('t',0,r0),rf('t',1,r12),rf('t',2,r12))
    else:
        rot=' '.join('(&o->c0)[%d].v = hk_rot_inv(%s, %s.v);'%(i,a3,rf('b',i,b[i])) for i in (2,1,0)); h=''
    im=h+'static inline void im(hk_mat3* o, hk_mat3& a, const hk_mat3& b) { %s %s }\n'%(cp,rot)
    c='cross3(p, q)' if cr else 'cross3(%s.v, %s.v)'%(rf('r',0,w[0]),rf('r',1,w[1]))
    T[f'{cn} t{r0}{r12} in{inp} b{b} w{w} {cr}']=G+im+'void fn_00e609b4(char* o, hk_mat3& a, hk_mat3& b, const hk_col& x, const hk_col& y) { hk_mat3 r; vf4 p = nr(x.v), q = nr(y.v); %s.v = p; %s.v = q; %s.v = %s; im((hk_mat3*)(o + 32), a, r); im((hk_mat3*)(o + 80), b, r); }'%(rf('r',0,w[0]),rf('r',1,w[1]),rf('r',2,w[2]),c)
r=E(0xe609b4,T); pickle.dump((r,T),open(os.environ['S']+'/h20.pkl','wb')) if 0 else None
for x in r[:14]: print(x)
