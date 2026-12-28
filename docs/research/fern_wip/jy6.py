from hv1 import *; import itertools
s=open(S+'/hp/jy2.cpp').read(); init('00e89540',s); i=s.index('m_112 = a; m_128 = b;'); e=s.index('}\n// as'); print(s[i:e])
Dd=['hkV d; d.q = vec_sub(m_48.q, m_32.q);','V4 d = vec_sub(m_48.q, m_32.q);']
P_=['const float *px = (float*)&d; const float &d0 = px[0], &d1 = px[1], &d2 = px[2];','#define G(i) (((float*)&d)[i])','#define G(i) (*(float*)((char*)&d + 4 * i))','#define G(i) (((union { V4 q; float f[4]; }*)&d)->f[i])','#define G(i) (((float*)(void*)(int)&d)[i])']
P_=[P_[0]]+['const float &d0 = %s, &d1 = %s, &d2 = %s;'%tuple(x.replace('i',str(k)) for k in range(3)) for x in ('((float*)&d)[i]','*(float*)((char*)&d + 4 * i)')]+['','','']
A3=[('d0','d1','d2')]*3+[('g(d, 0)','g(d, 1)','g(d, 2)'),('g2(d, 0)','g2(d, 1)','g2(d, 2)'),('g3(d, 0)','g3(d, 1)','g3(d, 2)')]
HH='''template <class T> static inline const float& g(const T& v, int i) { return ((const float*)&v)[i]; } template <class T> static inline float g2(const T& v, int i) { return ((const float*)&v)[i]; } template <class T> static inline float& g3(T& v, int i) { return reinterpret_cast<float*>(&v)[i]; }
'''
J=[]
ORD=['u.f[0] = 1.0f / X; u.f[1] = 1.0f / Y; u.f[2] = 1.0f / Z; u.i[3] = 0;','{ const float x = X, y = Y, z = Z; u.f[0] = 1.0f / x; u.f[1] = 1.0f / y; u.f[2] = 1.0f / z; u.i[3] = 0; }','{ const float y = 1.0f / Y, z = 1.0f / Z, x = 1.0f / X; u.f[0] = x; u.f[1] = y; u.f[2] = z; u.i[3] = 0; }']
Sc=['typedef union { float f[4]; int i[4]; V4 q; } UF; UF t1; %s UF u; UF t2; ','typedef union { float f[4]; int i[4]; V4 q; } UF; %s UF t1; UF u; UF t2; ']
for (a,d),(b,p),(c,o),(f,sc) in itertools.product(enumerate(Dd),enumerate(P_),enumerate(ORD),enumerate(Sc)):
  body='m_112 = a; m_128 = b; m_144 = c; hkV &x = m_64, &y = m_80, &w = m_96; x = a; '+sc%d+'t1.f[0] = 0.0625f; const V4 s1 = vec_splat(t1.q, 0); y.q = vec_add(x.q, vec_madd(%s, s1, ZERO())); '%('d' if a else 'd.q')+p+' '+o.replace('X',A3[b][0]).replace('Y',A3[b][1]).replace('Z',A3[b][2])+' t2.f[0] = 16.0f; const V4 s2 = vec_splat(t2.q, 0); w.q = vec_sel(vec_madd(u.q, s2, ZERO()), ZERO(), kw); sel0(x); sel0(y); '
  J.append((s[:i].replace('void Q::f(',HH+'void Q::f(')+body+s[e:],(a,b,c,f)))
R=ev(J,out='hp/jy6',top=6); raw(open(S+'/hp/jy6.cpp').read(),n=0,m=60)
