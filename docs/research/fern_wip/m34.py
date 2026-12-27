from hj import *
from hk1 import HKV,O1
import threading
T=float(sys.argv[1]); W=sys.argv[2:]
VF=lambda p,n: ' '.join('virtual void %s%d();'%(p,i) for i in range(n))
HV='''struct hkV { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void zero() { const V4 z = {0,0,0,0}; q = z; } void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } };
'''
B22='''struct B22 : hkBaseObject { u16 m_mem, m_ref; B22() { m_ref = 1; } virtual ~B22() {} void* operator new(__SIZE_TYPE__ n) { B22* b = static_cast<B22*>(TM->allocateChunk(n, 22)); b->m_mem = (u16)n; return b; } void operator delete(void* p) { TM->deallocateChunk(p, static_cast<B22*>(p)->m_mem, 22); } };
'''
D=[]
def F(a_,sym,body,more=(),**o): D.append((a_,sym,body,list(more),o))



SPL='static inline V4 spl(float f) { union { V4 q; float r[4]; } u; u.r[0] = f; return vec_splat(u.q, 0); }\n'
IQ='static inline V4 isq(V4 l) { const V4 z = {0,0,0,0}; V4 r = vec_rsqrte(l); vector bool int m = vec_cmpeq(z, l); V4 rr = vec_madd(r, r, z); V4 h = vec_madd(r, g_0120e230, z); V4 e = vec_madd(vec_nmsub(l, rr, (V4){1.0f,1.0f,1.0f,1.0f}), h, r); return vec_sel(e, z, m); }'
def O_(n): return VF('o',n)
TF='struct Tf { hkV c[4]; };'
import itertools,random
OPS=HV+SPL+TF+' extern const V4 @{g}; static inline V4 zz() { const V4 z = {0,0,0,0}; return z; } static inline void mu(hkV& o, const hkV& a, const hkV& b) { o.q = vec_madd(a.q, b.q, zz()); } static inline void ma(hkV& o, const hkV& a, const hkV& b) { o.q = vec_madd(a.q, b.q, o.q); } static inline void br(hkV& o, const hkV& a, int i); static inline void ad(hkV& o, const hkV& a, const hkV& b) { o.q = vec_add(a.q, b.q); } static inline void su(hkV& o, const hkV& a, const hkV& b) { o.q = vec_sub(a.q, b.q); } static inline void abs_(hkV& o, const hkV& a) { o.q = vec_andc(a.q, @{g}); } static inline void sa(hkV& o, float f) { @{sa} } #define BR(o, a, i) o.q = vec_splat(a.q, i)\n'.replace('static inline void br(hkV& o, const hkV& a, int i); ','').replace(' #define BR(o, a, i) o.q = vec_splat(a.q, i)','')
def body(rnd):
    R=random.Random(rnd); 
    cn=R.choice([('t.c[0]','t.c[1]','t.c[2]'),('c0','c1','c2')]); pre='' if cn[0]!='c0' else 'const hkV& c0 = t.c[0]; const hkV& c1 = t.c[1]; const hkV& c2 = t.c[2]; '
    v='xyw'
    nm=R.choice([0,1,2])
    L=['hkV %s; %s.q = vec_splat(h.q, %d);'%(v[i],v[i],i) for i in range(3)]
    M=['mu(%s, %s, %s);'%(v[i],*( (v[i],cn[i]) if nm!=1 else (cn[i],v[i]))) for i in range(3)]
    A=['abs_(%s, %s);'%(v[i],v[i]) for i in range(3)]
    st=R.choice([0,1,2])
    if st==0: p=' '.join(L+M+A)
    elif st==1: p=' '.join(L[i]+' '+M[i]+' '+A[i] for i in range(3))
    else: p=' '.join(L[i]+' '+M[i] for i in range(3))+' '+' '.join(A)
    rr='hkV rr; sa(rr, r);'
    s=R.choice(['hkV e; ad(e, x, y); hkV e2; ad(e2, w, rr); ad(e, e, e2);','hkV e, e2; ad(e2, w, rr); ad(e, x, y); ad(e, e, e2);','ad(x, x, y); ad(w, w, rr); hkV e; ad(e, x, w);'])
    m='hkV m; { hkV a, b, d; a.q = vec_splat(c.q, 0); b.q = vec_splat(c.q, 1); d.q = vec_splat(c.q, 2); m.q = t.c[3].q; ma(m, a, %s); ma(m, b, %s); ma(m, d, %s); }'%cn
    if R.random()<.5: m='hkV m; m.q = vec_madd(vec_splat(c.q, 0), %s.q, t.c[3].q); m.q = vec_madd(vec_splat(c.q, 1), %s.q, m.q); m.q = vec_madd(vec_splat(c.q, 2), %s.q, m.q);'%cn
    od=R.choice([[p,rr,m,s],[p,rr,s,m],[p,m,rr,s],[rr,p,m,s],[m,p,rr,s]])
    f=R.choice(['hkV n; n.q = vec_sub(zz(), e.q); ad(o.b, e, m); ad(o.a, n, m);','hkV n; n.q = vec_sub(zz(), e.q); ad(o.a, n, m); ad(o.b, e, m);','hkV n; n.q = vec_sub(zz(), e.q); ad(o.b, m, e); ad(o.a, m, n);'])
    return pre+' '.join(od)+' '+f
ALL=list(dict.fromkeys(body(i) for i in range(900)))
SA=['(float&)o.q = f; o.q = vec_splat(o.q, 0);','o.q = spl(f);','V4 k; *(float*)&k = f; o.q = vec_splat(k, 0);','union { V4 q; float f[4]; } k; k.f[0] = f; o.q = vec_splat(k.q, 0);']
for a,g,p,h,c,r in (('00d81e54','g_01216530','u32 y[31]; hkV m_144, m_160;','m_144','m_160','r'),('00d8e9e8','g_012175e0','u32 y[3]; hkV m_32, m_48;','m_32','m_48','r + m_16')):
    F(a,'._ZNK2BS1gERK2TffR2Aa',OPS+'struct Aa { hkV a, b; }; struct BS { u32 z[4]; float m_16; @{pad} void g(const Tf& t, float r, Aa& o) const; }; static inline void ab(Aa& o, const Tf& t, const hkV& h, const hkV& c, float r) { @{s} }\nvoid BS::g(const Tf& t, float r, Aa& o) const { @{b} }',g=[g],pad=[p],sa=SA,s=ALL,b=['ab(o, t, %s, %s, %s);'%(h,c,r)])
if __name__=='__main__':
    for a,sym,body,more,o in D:
        if W and a not in W: continue
        if os.path.exists(S+'/hkok/%s.cpp'%a): continue
        try: go(a,sym,body,dict(O1,**o),T,more,hk=HKV)
        except Exception as e: print(a,'ERR',repr(e)[:200])
