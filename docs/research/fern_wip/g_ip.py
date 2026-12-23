def gen(R):
    t='#include "wkc2_vmath.h"\n'
    td=['t.r.c%d','(&t.r.c0)[%d]','t.r.col_(%d)']
    def tc(i):
        k=R([0,1,2])
        if i==3: return ['t.t','(&t.r.c0)[3]','*(&t.r.c0 + 3)'][k]
        return ['t.r.c%d','(&t.r.c0)[%d]','*(&t.r.c0 + %d)'][k]%i
    def oc(i,k):
        if i==3: return ['o->t','(&o->r.c0)[3]','*(&o->r.c0 + 3)'][k]
        return ['o->r.c%d','(&o->r.c0)[%d]','o->r.col(%d)'][k]%i
    form=R(range(7)); k=R([0,1,2])
    o=R([(0,1,2,3),(3,2,1,0),(0,1,2,3)])
    same=R([0,1])
    kk=R([0,1,2])
    def T(i): return (['t.t','(&t.r.c0)[3]','*(&t.r.c0 + 3)'][kk] if i==3 else ['t.r.c%d','(&t.r.c0)[%d]','*(&t.r.c0 + %d)'][kk]%i) if same else tc(i)
    v=R(['.v',''])
    if form==0: cp='hk_mat4 t; '+' '.join('%s%s = %s%s;'%(T(i),v,oc(i,k),v) for i in o)
    elif form==1: cp='hk_mat4 t; '+' '.join('vf4 x%d = %s.v;'%(i,oc(i,k)) for i in o)+' '+' '.join('%s.v = x%d;'%(T(i),i) for i in o)
    elif form==2: cp='hk_mat4 t; t.r = o->r; %s = %s;'%(T(3),oc(3,k))
    elif form==3: cp='hk_mat4 t; for (int i = 0; i < 4; i++) (&t.r.c0)[i] = (&o->r.c0)[i];'
    elif form==4: cp='hk_mat4 t(*o);'
    elif form==5:
        t+='static inline void cpy(hk_mat4* p, const hk_mat4* o) { %s }\n'%' '.join('%s = %s;'%(T(i).replace('&t.','&p->').replace('t.r','p->r').replace('t.t','p->t'),oc(i,k)) for i in o); cp='hk_mat4 t; cpy(&t, o);'
    else:
        t+='static inline void cpy(hk_mat4& t, const hk_mat4& p) { const hk_mat4* o = &p; %s }\n'%' '.join('%s%s = %s%s;'%(T(i),v,oc(i,k),v) for i in o); cp='hk_mat4 t; cpy(t, *o);'
    w=R([0,1,2])
    if w==0: b='%s hk_xform_mul(o, t, b);'%cp
    elif w==1: t+='static inline void ip(hk_mat4* o, const hk_mat4& b) { %s hk_xform_mul(o, t, b); }\n'%cp; b='ip(o, b);'
    else:
        t+='struct T : hk_mat4 { inline T(const hk_mat4* o) { %s } };\n'%cp.replace('hk_mat4 t; ','hk_mat4& t = *this; ').replace('hk_mat4 t(*o);','hk_mat4& t = *this; t = *o;'); b='T t(o); hk_xform_mul(o, t, b);'
    return t+'extern "C" void fn_00c8a0e8(hk_mat4* o, const hk_mat4& b) { %s }\n'%b
