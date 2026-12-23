def gen(R):
    t='#include "wkc2_vmath.h"\n'
    t+=R(['struct V4 { vf4 m; inline V4() {} inline V4(vf4 v) { m = v; } inline V4(const V4& o) { m = o.m; } inline vf4 get() const { return m; } inline V4& operator=(const V4& o) { m = o.m; return *this; } };','struct V4 { vf4 m; inline V4() {} inline V4(vf4 v) { m = v; } inline vf4 get() const { return m; } };','struct V4 { vf4 m; inline V4() {} inline explicit V4(vf4 v) { m = v; } inline vf4 get() const { return m; } inline V4& operator=(const V4& o) { m = o.m; return *this; } };'])+'\n'
    vp=R(['V4 vec','const V4& vec']); g=R(['vec.get()','vec.m'])
    cp=R(['V4 a, V4 b, V4 c, V4 d','const V4& a, const V4& b, const V4& c, const V4& d'])
    ctor=R(['{ c0 = a; c1 = b; c2 = c; c3 = d; }',': c0(a), c1(b), c2(c), c3(d) {}'])
    sp='x = vec_splat(%s, 0); y = vec_splat(%s, 1); z = vec_splat(%s, 2); w = vec_splat(%s, 3);'%((g,)*4)
    dc='vf4 t0, t1, res; vf4 x, y, z, w; '
    ma=R(['t0 = vec_madd(c0.m, x, VF4(0.0f)); t1 = vec_madd(c1.m, y, VF4(0.0f)); t0 = vec_madd(c2.m, z, t0); t1 = vec_madd(c3.m, w, t1); ','t0 = vec_madd(c0.get(), x, VF4(0.0f)); t1 = vec_madd(c1.get(), y, VF4(0.0f)); t0 = vec_madd(c2.get(), z, t0); t1 = vec_madd(c3.get(), w, t1); '])
    r=R(['res = vec_add(t0, t1); return V4(res);','return V4(vec_add(t0, t1));'])
    acc=R(['const V4& col(int i) const { return *(&c0 + i); }','V4 col(int i) const { return *(&c0 + i); }','V4 col(int i) const { return (&c0)[i]; }'])
    t+='struct M4 { V4 c0, c1, c2, c3; inline M4() {} inline M4(%s) %s\n inline %s\n inline const V4 mul(%s) const { %s }\n'%(cp,ctor,acc,vp,dc+sp+' '+ma+r)
    q=R(['m.c%d','m.col(%d)']); mp=R(['const M4& m','const M4& m'])
    k=R(range(3))
    if k==0: b='return M4('+', '.join('mul(%s)'%(q%i) for i in range(4))+');'
    elif k==1: b='V4 a = mul(%s); V4 b = mul(%s); V4 c = mul(%s); V4 d = mul(%s); return M4(a, b, c, d);'%tuple(q%i for i in range(4))
    else: b='M4 r; '+' '.join('r.c%d = mul(%s);'%(i,q%i) for i in range(4))+' return r;'
    t+=' inline const M4 mulm(%s) const { %s }\n'%(mp,b)
    t+=R([' inline M4(const M4& o) { c0 = o.c0; c1 = o.c1; c2 = o.c2; c3 = o.c3; }\n','',' inline M4& operator=(const M4& o) { c0 = o.c0; c1 = o.c1; c2 = o.c2; c3 = o.c3; return *this; }\n'])+'};\n'
    t+='extern "C" M4 fn_00be97a0(const M4& a, const M4& b) { %s }\n'%R(['return a.mulm(b);','M4 r = a.mulm(b); return r;','M4 r; r = a.mulm(b); return r;'])
    return t
