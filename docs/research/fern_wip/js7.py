from hv1 import *; from hpre import H; from oclimb import *
A=H(); w=sys.argv[1]
if w=='g':
  pre=A+'''extern "C" { extern const V4 ca, cb, cd; } struct G { V4 m_0, m_16; int m_32, m_36, m_40, m_44, m_48[8]; V4 m_80, m_96; int m_112, p1[3]; V4 m_128, m_144, m_160, m_176; int m_192, m_196, m_200, m_204, m_208, m_212; G(); };
static inline V4 st4(float a, float b, float c, float d) { union { float f[4]; V4 q; } u; u.f[0] = a; u.f[1] = b; u.f[2] = c; u.f[3] = d; return u.q; }
static inline void zr(V4& v) { const V4 z = {0,0,0,0}; v = z; } static inline void as(V4& v, const V4& q) { v = q; }
G::G() { const V4 z = {0,0,0,0}; '''
  st=['m_0 = ca;','m_16 = cb;','((float*)&m_16)[3] = FF;','m_32 = 0;','m_36 = 0;','m_40 = -1;','m_80 = z;','m_96 = z;','m_112 = 0;','m_128 = z;','m_144 = z;','m_160 = z;','m_144 = st4(FF, 0.0f, 0.0f, 0.0f);','m_176 = cd;','m_192 = 0;','m_196 = 0;','m_200 = 0;','m_204 = 0;','m_208 = 0;','m_212 = 0;']
  st=[x.replace('FF','1.0f') for x in st]; P=' }\n// as ._ZN1GC1Ev 00f47a90\n'
  al=[]
  for x in st:
    m=re.match(r'(m_\d+) = (z|c.|st4.*);',x)
    if m: al.append([x,'zr(%s);'%m.group(1),'as(%s, %s);'%m.groups()] if m.group(2)=='z' else [x,'as(%s, %s);'%m.groups()])
  init('00f47a90',pre+P); r=climb(lambda q:pre+' '.join(q)+P,st,100,int(sys.argv[2]),'hp/js7g'+sys.argv[2],alts=al); raw(r,n=0,m=40)
if w=='f':
  T='''struct Rt { V4 a, b, c; }; struct Mo { char p[96]; V4 m_96; int a; Rt* m_116; }; struct Ve { V4 a, b; }; extern const V4 kmin, kone; extern const vector unsigned char pa, pb;
float f_(const Mo* m, const Ve* v) { const V4 z = {0,0,0,0}; const Rt* r = m->m_116; const V4 lo = vec_mergeh(r->a, r->c), hi = vec_mergel(r->a, r->c); const V4 r0 = vec_mergeh(lo, r->b), r1 = vec_perm(lo, r->b, pa), r2 = vec_perm(hi, r->b, pb);
 V4 w = vec_madd(vec_splat(v->b, 0), r0, z); w = vec_madd(vec_splat(v->b, 1), r1, w); w = vec_madd(vec_splat(v->b, 2), r2, w);
 const V4 q = vec_max(m->m_96, kmin); V4 e = vec_re(q); e = vec_madd(vec_nmsub(e, q, kone), e, e);
 w = vec_madd(w, w, z); V4 l = vec_madd(v->a, v->a, z); l = vec_madd(l, vec_splat(e, 3), z); const V4 s = vec_add(vec_madd(e, w, z), l); V4 t = vec_add(s, vec_sld(s, s, 8)); t = vec_add(t, vec_sld(s, s, 4)); union { V4 q; float f[4]; } u; u.q = t; return u.f[0]; }
// as ._Z2f_PK2MoPK2Ve 00ff1ca0
'''
  go('00ff1ca0',A+T,[],sh=0)
