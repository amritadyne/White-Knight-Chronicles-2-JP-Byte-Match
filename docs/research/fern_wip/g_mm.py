def gen0(R):
    t='#include "wkc2_vmath.h"\n'
    t+=R(['struct HV { vf4 v; inline HV() {} inline HV(const HV& o) { v = o.v; } inline HV& operator=(const HV& o) { v = o.v; return *this; }','struct HV { vf4 v;'])
    acc=R(['m.col(%d).v','m.c%d.v'])
    ops=['vf4 x = vec_splat(b.v, 0);','vf4 y = vec_splat(b.v, 1);','vf4 z = vec_splat(b.v, 2);']
    m3=[acc%i for i in range(3)]
    e=R(range(4))
    if e==0: body='vf4 x = vec_splat(b.v, 0); vf4 y = vec_splat(b.v, 1); vf4 z = vec_splat(b.v, 2); vf4 r = vec_madd(x, %s, VF4(0.0f)); r = vec_madd(y, %s, r); r = vec_madd(z, %s, r); v = r;'%tuple(m3)
    elif e==1: body='vf4 q = b.v; vf4 r = vec_madd(vec_splat(q, 0), %s, VF4(0.0f)); r = vec_madd(vec_splat(q, 1), %s, r); r = vec_madd(vec_splat(q, 2), %s, r); v = r;'%tuple(m3)
    elif e==2: body='v = hk_rot(%s, %s, %s, b.v);'%tuple(m3)
    else: body='vf4 q = b.v; vf4 c0 = %s; vf4 c1 = %s; vf4 c2 = %s; vf4 x = vec_splat(q, 0); vf4 y = vec_splat(q, 1); vf4 z = vec_splat(q, 2); vf4 r = vec_madd(x, c0, VF4(0.0f)); r = vec_madd(y, c1, r); v = vec_madd(z, c2, r);'%tuple(m3)
    t+=' inline void rot(const struct M3& m, const HV& b); };\n'
    t+='struct M3 { HV c0, c1, c2; '+R(['','inline M3() {} inline M3(const M3& o) { c0 = o.c0; c1 = o.c1; c2 = o.c2; } ','inline M3() {} '])+'inline HV& col(int i) { return (&c0)[i]; } inline const HV& col(int i) const { return (&c0)[i]; } };\n'
    t+='inline void HV::rot(const M3& m, const HV& b) { %s }\n'%body
    cp=R(['M3 t = a;','M3 t; t = a;','M3 t(a);','M3 t; t.c0 = a.c0; t.c1 = a.c1; t.c2 = a.c2;','M3 t; t.col(0) = a.col(0); t.col(1) = a.col(1); t.col(2) = a.col(2);','M3 t; t.c2 = a.c2; t.c1 = a.c1; t.c0 = a.c0;','HV t[3]; t[0] = a.c0; t[1] = a.c1; t[2] = a.c2;'])
    if 'HV t[3]' in cp: cp=cp.replace('HV t[3]; ','M3 t; ').replace('t[0]','t.c0').replace('t[1]','t.c1').replace('t[2]','t.c2')
    c=R(['.c%d','.col(%d)']); c2=R(['.c%d','.col(%d)'])
    o=R([(0,1,2),(2,1,0),(2,0,1),(1,0,2)])
    l=R(range(4))
    if l<2: b=' '.join('o%s.rot(t, b%s);'%(c%i,c2%i) for i in o)
    elif l==2: b='for (int i = 0; i < 3; i++) o.col(i).rot(t, b.col(i));'
    else: b='HV r; '+' '.join('r.rot(t, b%s); o%s = r;'%(c2%i,c%i) for i in o)
    if R([0,1,1]):
        x=R(range(7))
        cp={0:'M3 u; '+cp,1:cp+' M3 u;',2:'M3 u = a; M3 t = u;',3:'M3 u(a); M3 t; t = u;',4:'const M3& t = u_;',5:'M3 t = u_;',6:'M3 t = get(a);'}[x]
        lp=R([b,b,'for (int i = 2; i >= 0; i--) o.col(i).rot(t, b.col(i));','for (int i = 2; i >= 0; i--) { HV r; r.rot(t, b.col(i)); o.col(i) = r; }'])
        if x==6: t+='static inline M3 get(const M3& a) { %s }\n'%R(['return a;','M3 r = a; return r;','M3 r = a; return M3(r);'])
        pa='M3 u_' if x in (4,5) else 'const M3& a'
        t+='static inline void mul(M3& o, %s, const M3& b) { %s %s }\nextern "C" void fn_00cc0594(M3& o, const M3& a, const M3& b) { mul(o, a, b); }\n'%(pa,cp,lp)
        return t
    if R([0,1]): t+='extern "C" void fn_00cc0594(M3& o, const M3& a, const M3& b) { %s %s }\n'%(cp,b)
    else: t+='static inline void mul(M3& o, const M3& a, const M3& b) { %s %s }\nextern "C" void fn_00cc0594(M3& o, const M3& a, const M3& b) { mul(o, a, b); }\n'%(cp,b)
    return t

def gen(R):
    t=gen0(R); k=R(range(4))
    if k:
        t=t.replace('extern "C" void fn_00cc0594(M3& o,','extern "C" void fn_00cc0594(M3* o,')
        i=t.index('extern "C" void fn_00cc0594')
        b=t[i:]
        if 'mul(o' in b: b=b.replace('mul(o','mul(*o')
        else: b=b.replace(' o.',' o->')
        t=t[:i]+b
        if k>=2 and 'static inline void mul(M3& o,' in t:
            m=t.index('static inline void mul(M3& o,')
            l=t[m:].split('\n')[0]; l2=l.replace('mul(M3& o,','mul(M3* o,').replace(' o.',' o->')
            t=t.replace(l,l2).replace('mul(*o','mul(o')
    return t
