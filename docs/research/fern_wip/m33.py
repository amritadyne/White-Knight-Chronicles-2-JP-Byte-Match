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
BX=HV+SPL+TF+' extern const V4 @{g}; struct Aa { hkV a, b; }; struct BS { u32 z[4]; float m_16; @{pad} void g(const Tf& t, float r, Aa& o) const; }; static inline void ab(Aa& o, const Tf& t, const hkV& h, const hkV& c, float r) { const V4 z = {0,0,0,0}; @{pre} @{x} @{sr} @{m} @{s} }\nvoid BS::g(const Tf& t, float r, Aa& o) const { @{b} }'
X=[]
for od in ('XYZ','ZXY'):
  for late in (0,1):
    n={'X':0,'Y':1,'Z':2}
    m=' '.join('V4 %s = vec_madd(vec_splat(h.q, %d), @{C%d}, z);'%(c.lower()+'0',n[c],n[c]) for c in od)
    a=' '.join('V4 %s = vec_andc(%s0, @{g});'%(c.lower(),c.lower()) for c in od)
    if late: X.append(m+' '+a)
    else: X.append(' '.join('V4 %s = vec_andc(vec_madd(vec_splat(h.q, %d), @{C%d}, z), @{g});'%(c.lower(),n[c],n[c]) for c in od))
PRE=[('','t.c[0].q','t.c[1].q','t.c[2].q'),('const hkV& c0 = t.c[0]; const hkV& c1 = t.c[1]; const hkV& c2 = t.c[2];','c0.q','c1.q','c2.q'),('const hkV& c2 = t.c[2]; const hkV& c1 = t.c[1]; const hkV& c0 = t.c[0];','c0.q','c1.q','c2.q')]
def gaab(g):
  out=[]
  for p in PRE:
    for x in X:
      for sr in ('hkV k; k(0) = r; V4 rr = vec_splat(k.q, 0);','V4 rr = spl(r);'):
        for m in ('V4 m = vec_madd(vec_splat(c.q, 0), @{C0}, t.c[3].q); m = vec_madd(vec_splat(c.q, 1), @{C1}, m); m = vec_madd(vec_splat(c.q, 2), @{C2}, m);',):
          for s in ('V4 s = vec_add(vec_add(x, y), vec_add(z1, rr));','V4 s = vec_add(vec_add(x, y), vec_add(z1, rr));'):
            for po in (0,1):
              A=[p[0],x,sr,m]
              if po==1: A=[p[0],sr,x,m]
              t=' '.join(A)+' '+s+' V4 n = vec_sub(z, s); o.b.q = vec_add(s, m); o.a.q = vec_add(n, m);'
              t=t.replace('V4 z = vec_andc','V4 z1 = vec_andc').replace('z0','zz0').replace('@{C0}',p[1]).replace('@{C1}',p[2]).replace('@{C2}',p[3]).replace('@{g}',g)
              out.append(t)
  return list(dict.fromkeys(out))
BX=BX.replace('@{pre} @{x} @{sr} @{m} @{s}','@{s}')
for a,g,p,h,c,r in (('00d81e54','g_01216530','u32 y[31]; hkV m_144, m_160;','m_144','m_160','r'),('00de1270','g_01219df0','u32 y[3]; hkV m_32, m_48;','m_48','m_32','r'),('00d8e9e8','g_012175e0','u32 y[3]; hkV m_32, m_48;','m_32','m_48','r + m_16')):
    F(a,'._ZNK2BS1gERK2TffR2Aa',BX,g=[g],pad=[p],s=gaab(g),b=['ab(o, t, %s, %s, %s);'%(h,c,r)])
F('00c8c034','._Z1fff','struct Mc { float f[8]; }; extern const Mc g_0141e160; static inline float g(float t) { return t + t * -0.121079f * t + t * -0.0935229f * t * t; } static inline float at(float ay, float ax) { if (ay <= ax) return g(ay / (ax + g_0141e160.f[6])); return 1.5707964f - g(ax / (ay + g_0141e160.f[6])); }\nfloat f(float y, float x) { @{b} if (x < 0.0f) r = 3.1415927f - r; if (@{y} < 0.0f) r = -r; return r; }',y=['y','q'],b=['const float ay = __builtin_fabsf(y), ax = __builtin_fabsf(x); const float q = y; float r = at(ay, ax);','const float ay = __builtin_fabsf(y); const float ax = __builtin_fabsf(x); float r; const float q = y; if (ay <= ax) r = g(ay / (ax + g_0141e160.f[6])); else r = 1.5707964f - g(ax / (ay + g_0141e160.f[6]));','const float q = y; float r = at(__builtin_fabsf(q), __builtin_fabsf(x));'])
F('00d8b0b4','._Z1fRK3hkVS1_S1_RS_',HV+SPL+'static inline float dot(V4 x, V4 y) { const V4 z = {0,0,0,0}; V4 m = vec_madd(x, y, z); V4 k = vec_add(m, vec_sld(m, m, 8)); union { V4 q; float f[4]; } r; r.q = vec_add(k, vec_sld(m, m, 4)); return r.f[0]; }\nvoid f(const hkV& a, const hkV& b, const hkV& c, hkV& o) { V4 d = vec_sub(b.q, a.q); V4 e = vec_sub(c.q, b.q); const float t = -dot(e, d); const float n = dot(e, e); @{b} }',b=['if (t <= 0.0f) o.q = b.q; else if (!(n > t)) o.q = c.q; else o.q = vec_madd(e, spl(t / n), b.q);','if (t <= 0.0f) o.q = b.q; else { const float m = n; const float k = t; if (m <= k) o.q = c.q; else o.q = vec_madd(e, spl(t / n), b.q); }','if (0.0f >= t) o.q = b.q; else if (t >= n) o.q = c.q; else o.q = vec_madd(e, spl(t / n), b.q);','if (t > 0.0f) { if (n > t) o.q = vec_madd(e, spl(t / n), b.q); else o.q = c.q; } else o.q = b.q;'])
if __name__=='__main__':
    for a,sym,body,more,o in D:
        if W and a not in W: continue
        if os.path.exists(S+'/hkok/%s.cpp'%a): continue
        try: go(a,sym,body,dict(O1,**o),T,more,hk=HKV)
        except Exception as e: print(a,'ERR',repr(e)[:200])
