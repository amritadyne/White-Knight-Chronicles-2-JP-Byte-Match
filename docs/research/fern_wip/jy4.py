from hv1 import *; import itertools
s=open(S+'/hp/jy2.cpp').read(); init('00e89540',s); i=s.index('const float *px') if 'const float *px' in s else s.index('const float &d0'); e=s.index(' sel0(x);')
D=['for (int k = 0; k < 3; k++) u.f[k] = 1.0f / p[k]; u.i[3] = 0;','for (int k = 0; k < 3; k++) { const float t = p[k]; u.f[k] = 1.0f / t; } u.i[3] = 0;','for (int k = 2; k >= 0; k--) u.f[k] = 1.0f / p[k]; u.i[3] = 0;','u.f[0] = 1.0f / p[0]; u.f[1] = 1.0f / p[1]; u.f[2] = 1.0f / p[2]; u.i[3] = 0;']
P_=['const float* const p = (const float*)&d;','const float* p = &((float*)&d)[0];']
O=['w.q = vec_madd(u.q, SPL, ZERO()); sel0(w);','w.q = vec_sel(vec_madd(u.q, SPL, ZERO()), ZERO(), kw);','V4 g = vec_madd(u.q, SPL, ZERO()); w.q = vec_sel(g, ZERO(), kw);','V4 g = u.q; g = vec_madd(g, SPL, ZERO()); w.q = vec_sel(g, ZERO(), kw);']
H=['static inline V4 sp(float f) { union { float f[4]; V4 q; } m; m.f[0] = f; return vec_splat(m.q, 0); }\n']
AM=re.search(r'am\(y, x, d, 0\.0625f\);',s).group(0)
A=[AM,'y.q = vec_add(x.q, vec_madd(d.q, sp(0.0625f), ZERO()));','{ const V4 z = vec_madd(d.q, sp(0.0625f), ZERO()); y.q = vec_add(x.q, z); }']
j0=s.index('static inline void ms('); J=[]
for (a,d),(b,p),(c,o),(f,am) in itertools.product(enumerate(D),enumerate(P_),enumerate(O),enumerate(A)):
  J.append((s[:j0]+H[0]+s[j0:i].replace(AM,am)+p+' union { float f[4]; int i[4]; V4 q; } u; '+d+' '+o.replace('SPL','sp(16.0f)')+s[e:],(a,b,c,f)))
R=ev(J,out='hp/jy4',top=6); raw(open(S+'/hp/jy4.cpp').read(),n=0,m=60)
