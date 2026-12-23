def gen(R):
    t='#include "wkc2_vmath.h"\n#define A(n) \nstruct HV { vf4 v; inline HV() {} };\n'.replace('#define A(n) \n','')
    t+=R(['struct HR { HV c0, c1, c2; inline const HV& col(int i) const { return (&c0)[i]; } };','struct HR { HV c[3]; inline const HV& col(int i) const { return c[i]; } };','struct HR { HV c0, c1, c2; inline const HV& col(int i) const { return *(const HV*)((const char*)this + i * 16); } };','struct HR { HV c0, c1, c2; inline HV& col(int i) { return (&c0)[i]; } inline const HV& col(int i) const { return const_cast<HR*>(this)->col(i); } };'])+'\n'
    t+=R(['struct HT { HR r; HV t; };','struct HT { HR r; HV t; inline const HR& rot() const { return r; } inline const HV& tr() const { return t; } };'])+'\n'
    g=R(['{n}.v','{n}.v'])
    c=[R(['r.col(%d).v','r.c%d.v'])%i if 'HV c0' in t else 'r.col(%d).v'%i for i in range(3)]
    d=['vf4 c%d = %s;'%(i,c[i]) for i in range(3)]
    if R([0,1]): d=[d[0],d[2],d[1]]
    P1='((vector unsigned char){8, 9, 10, 11, 20, 21, 22, 23, 12, 13, 14, 15, 0, 0, 0, 0})'; P2='((vector unsigned char){0, 1, 2, 3, 24, 25, 26, 27, 4, 5, 6, 7, 0, 0, 0, 0})'
    P1=P1.replace(' 0, 0, 0, 0}',R([' 0, 0, 0, 0}',' 28, 29, 30, 31}'])); 
    tr=['vf4 t0 = vec_mergeh(c0, c2);','vf4 t1 = vec_mergel(c0, c2);']
    if R([0,1]): tr.reverse()
    rr=['vf4 r0 = vec_mergeh(t0, c1);','vf4 r1 = vec_perm(t0, c1, %s);'%P1,'vf4 r2 = vec_perm(t1, c1, %s);'%P2]
    sp=['vf4 x = vec_splat(%s, 0);','vf4 y = vec_splat(%s, 1);','vf4 z = vec_splat(%s, 2);']
    b=R(['b.v','q']); sp=[s%b for s in sp]
    q=['vf4 q = b.v;'] if b=='q' else []
    k=R(range(5))
    if k==0: body=q+d+tr+rr+sp
    elif k==1: body=q+sp+d+tr+rr
    elif k==2: body=d+tr+rr+q+sp
    elif k==3: body=d+q+tr+rr+sp
    else: body=d+tr+q+[rr[0],sp[0],rr[1],sp[1],rr[2],sp[2]]
    m=R(['v = vec_madd(z, r2, vec_madd(y, r1, vec_madd(x, r0, VF4(0.0f))));','vf4 o = vec_madd(x, r0, VF4(0.0f)); o = vec_madd(y, r1, o); v = vec_madd(z, r2, o);','vf4 z0 = VF4(0.0f); vf4 o = vec_madd(x, r0, z0); o = vec_madd(y, r1, o); v = vec_madd(z, r2, o);','vf4 o0 = vec_madd(x, r0, VF4(0.0f)); vf4 o1 = vec_madd(y, r1, o0); vf4 o2 = vec_madd(z, r2, o1); v = o2;'])
    if R([0,1]): m=m.replace('x, r0','r0, x').replace('y, r1','r1, y').replace('z, r2','r2, z')
    body.append(m)
    f='inline void rotInv(const HR& r, const HV& b) { '+' '.join(body)+' }'
    s=R(['inline void sub4(const HV& a, const HV& b) { v = vec_sub(a.v, b.v); }'])
    t=t.replace('struct HR',  'struct HR',1)
    t=t.replace('struct HV { vf4 v; inline HV() {} };','struct HR; struct HV { vf4 v; inline HV() {} '+s+' inline void rotInv(const HR& r, const HV& b); };')
    t+=f.replace('inline void rotInv','inline void HV::rotInv')+'\n'
    tt=R(['a.t','a.t']) if 'tr()' not in t else 'a.tr()'
    rot='a.r' if 'rot()' not in t else 'a.rot()'
    t+='extern "C" void fn_00c8e19c(HV* o, const HT& a, const HV& b) {\n    '+R(['HV h; h.sub4(b, %s); o->rotInv(%s, h);'%(tt,rot),'o->sub4(b, %s); o->rotInv(%s, *o);'%(tt,rot)])+'\n}\n'
    return t
