def gen(R):
    t='#include "wkc2_vmath.h"\nstruct HQ; struct HV { vf4 v; inline HV() {} inline void rot(const HQ& q, const HV& d); inline void rot(const HV& q, const HV& d); };\nstruct HQ { HV v; };\nstruct HT { HV t; HQ r; HV s; };\n'
    qv=R(['q.v.v','q.v.v','Q']); pre='vf4 Q = q.v.v; ' if qv=='Q' else ''
    dv=R(['d.v','d.v','D'])
    if dv=='D': pre=R([pre+'vf4 D = d.v; ','vf4 D = d.v; '+pre])
    w='vf4 w = vec_splat(%s, 3); '%qv
    k=R(['vf4 k = vec_madd(w, w, VF4(-0.5f)); ','vf4 k = vec_madd(w, w, VF4(-0.5f)); '])
    dt=R(['vf4 s = vec_splat(hk_dot3(%s, %s), 0); '%(qv,dv),'vf4 s = vec_splat(hk_dot3(%s, %s), 0); '%(dv,qv),'vf4 s = hk_dot3(%s, %s); s = vec_splat(s, 0); '%(qv,dv)])
    c='vf4 c = cross3(%s, %s); '%(qv,dv)
    r1='vf4 r = vec_madd(%s, k, VF4(0.0f)); '%dv; r2=R(['r = vec_madd(s, %s, r); '%qv,'r = vec_madd(%s, s, r); '%qv]); r3=R(['r = vec_madd(w, c, r); ','r = vec_madd(c, w, r); '])
    o=R(range(8))
    b=[w+k+dt+c+r1+r2+r3, w+k+r1+dt+r2+c+r3, dt+w+k+r1+r2+c+r3, w+k+r1+c+dt+r2+r3, c+w+k+dt+r1+r2+r3, dt+c+w+k+r1+r2+r3, w+c+dt+k+r1+r2+r3, w+dt+k+c+r1+r2+r3][o]
    b=pre+b+R(['v = vec_add(r, r);','r = vec_add(r, r); v = r;','v = r; v = vec_add(v, v);'])
    if R([0,1]): t+='inline void HV::rot(const HQ& q, const HV& d) { %s }\n'%b
    else: t+='inline void HV::rot(const HV& q, const HV& d) { %s }\ninline void HV::rot(const HQ& q, const HV& d) { rot(q.v, d); }\n'%b.replace('q.v.v','q.v')
    m='VF4(0.0f)'
    mu=R(['vec_madd(p.v, t.s.v, %s)'%m,'vec_madd(t.s.v, p.v, %s)'%m])
    body=R(['HV h; h.v = %s; HV x; x.rot(t.r, h); o->v = vec_add(x.v, t.t.v);','HV h; h.v = %s; h.rot(t.r, h); o->v = vec_add(h.v, t.t.v);','HV h; h.v = %s; HV x; x.rot(t.r, h); o->v = vec_add(t.t.v, x.v);','HV h; h.v = %s; o->rot(t.r, h); o->v = vec_add(o->v, t.t.v);','o->v = %s; o->rot(t.r, *o); o->v = vec_add(o->v, t.t.v);'])%mu
    t+='extern "C" void fn_00c8e110(HV* o, const HT& t, const HV& p) {\n    %s\n}\n'%body
    return t
