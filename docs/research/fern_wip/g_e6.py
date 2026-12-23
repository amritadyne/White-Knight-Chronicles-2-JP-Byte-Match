def gen(R):
    t='#include "wkc2_vmath.h"\n#define Z (vector float){0, 0, 0, 0}\n'
    def ref(m,i,k): return [f'{m}.c{i}',f'(&{m}.c0)[{i}]',f'{m}.col({i})',f'(*(&{m}.c0 + {i}))'][k]
    k1=R(range(4)); k2=R(range(4)); k3=R(range(4)); k4=R(range(4)); 
    # rotation helper
    q=R(['const hk_mat3&','hk_mat3&']) if k1!=2 else 'const hk_mat3&'
    inl=R([0,1,2])
    body=f'hk_rot_inv({ref("t",0,k1)}.v, {ref("t",1,k1)}.v, {ref("t",2,k1)}.v, b.v)'
    if inl==0: t+=f'static inline void ro(hk_col& o, {q} t, const hk_col& b) {{ o.v = {body}; }}\n'
    elif inl==1: t+=f'static inline void ro(hk_col& o, {q} t, const hk_col& b) {{ vf4 r = {body}; o.v = r; }}\n'
    else: t+=f'static inline void ro(hk_col& o, {q} t, const hk_col& b) {{ vf4 x0 = {ref("t",0,k1)}.v, x1 = {ref("t",1,k1)}.v, x2 = {ref("t",2,k1)}.v; o.v = hk_rot_inv(x0, x1, x2, b.v); }}\n'
    # copy
    c=R(range(5))
    A=lambda i:ref('a',i,k2); T=lambda i:ref('t',i,0 if k3==2 else k3)
    if c==0: cp='hk_mat3 t = a;'
    elif c==1: cp='hk_mat3 t; '+' '.join(f'{T(i)}.v = {A(i)}.v;' for i in range(3))
    elif c==2: cp='hk_mat3 t; '+' '.join(f'vf4 x{i} = {A(i)}.v;' for i in range(3))+' '+' '.join(f'{T(i)}.v = x{i};' for i in range(3))
    elif c==3: cp='hk_mat3 t; hk_mat_set(&t, a);'
    else: cp='hk_mat3 t; t = a;'
    o=R(['(&o->c0)[%d]','o->c%d'])
    loop=R([0,0,1])
    if loop: m='for (int i = 2; i >= 0; i--) ro((&o->c0)[i], t, b.col(i));'
    else: m=' '.join(f'ro({o%i}, t, {ref("b",i,k4)});' for i in (2,1,0))
    s=R([0,1])   # copy outside: this = inverse mul in place wrapper
    t+=f'static inline void im(hk_mat3* o, {R(["hk_mat3&","const hk_mat3&"])} a, const hk_mat3& b) {{ {cp} {m} }}\n'
    nf=R([0,1,2,3])
    t+=['static inline void nz(hk_col* o) { o->v = vec_madd(o->v, vec_splat(hk_rsqrt(hk_dot3(o->v, o->v)), 0), Z); }\n',
        'static inline void nz(hk_col* o) { vf4 q = o->v; o->v = vec_madd(q, vec_splat(hk_rsqrt(hk_dot3(q, q)), 0), Z); }\n',
        'static inline void nz(hk_col* o) { vf4 s = vec_splat(hk_rsqrt(hk_dot3(o->v, o->v)), 0); o->v = vec_madd(s, o->v, Z); }\n',
        'static inline void nz(hk_col* o) { vf4 s = hk_rsqrt(hk_dot3(o->v, o->v)); s = vec_splat(s, 0); o->v = vec_madd(o->v, s, Z); }\n'][nf]
    k5=R(range(4)); k5=0 if k5==2 else k5
    r=lambda i: ref('r',i,k5)
    v=R(['.v',''])
    st=R([0,1,2,3])
    if st==0: b=f'{r(0)}{v} = x{v}; nz(&{r(0)}); {r(1)}{v} = y{v}; nz(&{r(1)});'
    elif st==1: b=f'{r(0)}{v} = x{v}; {r(1)}{v} = y{v}; nz(&{r(0)}); nz(&{r(1)});'
    elif st==2: b=f'hk_col p = x, q = y; nz(&p); nz(&q); {r(0)}{v} = p{v}; {r(1)}{v} = q{v};'
    else: b=f'hk_col p = x; nz(&p); hk_col q = y; nz(&q); {r(0)}{v} = p{v}; {r(1)}{v} = q{v};'
    cr=R([0,1]) if st>1 else 0
    b+=f' {r(2)}.v = cross3(p.v, q.v);' if cr else f' {r(2)}.v = cross3({r(0)}.v, {r(1)}.v);'
    par=R(['hk_mat3& a, hk_mat3& b','hk_mat4& a_, hk_mat4& b_']); 
    if 'a_' in par: b='hk_mat3& a = a_.r; hk_mat3& b = b_.r; '+b
    pos=R([0,1])
    call='im((hk_mat3*)(o + 32), a, r); im((hk_mat3*)(o + 80), b, r);' if pos else 'im(&((S*)o)->a, a, r); im(&((S*)o)->b, b, r);'
    return t+'struct S { char p[32]; hk_mat3 a; hk_mat3 b; };\nextern "C" void fn_00e609b4(char* o, %s, const hk_col& x, const hk_col& y) { hk_mat3 r; %s %s }\n'%(par,b,call)
