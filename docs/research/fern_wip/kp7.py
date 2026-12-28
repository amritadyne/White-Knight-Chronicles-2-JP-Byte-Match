from hv1 import *; import itertools
s=open(S+'/hp/kp2i.cpp').read().replace('int R3::inv(','Rs R3::inv(').replace('int inv(','Rs inv(').replace('struct R3 :','enum Rs { OK_, FAIL_ }; struct R3 :'); init('00cc0700',s); J=[]
i=s.index('Rs R3::inv(float e)'); e=s.index('// as'); print(s[s.index('struct R3'):i][:900])
L=[('return ((float*)&q)[i]','return ((float*)&q)[i]'),]
TRs=['float t; t = E(0,1); E(0,1) = E(1,0); E(1,0) = t; t = E(0,2); E(0,2) = E(2,0); E(2,0) = t; t = E(1,2); E(1,2) = E(2,1); E(2,1) = t;',
'float t; t = E(1,0); E(1,0) = E(0,1); E(0,1) = t; t = E(2,0); E(2,0) = E(0,2); E(0,2) = t; t = E(2,1); E(2,1) = E(1,2); E(1,2) = t;',
'const float a = E(0,1), b = E(1,0); E(1,0) = a; E(0,1) = b; const float c = E(0,2), d = E(2,0); E(2,0) = c; E(0,2) = d; const float g = E(1,2), h = E(2,1); E(2,1) = g; E(1,2) = h;',
'const float b = E(1,0), a = E(0,1); E(1,0) = a; E(0,1) = b; const float d = E(2,0), c = E(0,2); E(2,0) = c; E(0,2) = d; const float h = E(2,1), g = E(1,2); E(2,1) = g; E(1,2) = h;']
Ef=[('((UF&)col(\\2)).f[\\1]',),('col(\\2).at(\\1)',),('X\\2.f[\\1]',),('((UF&)X\\2_).f[\\1]',),('((float*)this)[\\1 + 4 * \\2]',),('((UF*)this)[\\2].f[\\1]',),('X\\2_.at(\\1)',)]
pre={2:'UF& X0 = (UF&)a; UF& X1 = (UF&)b; UF& X2 = (UF&)c; ',3:'W& X0_ = col(0); W& X1_ = col(1); W& X2_ = col(2); ',6:'W& X0_ = a; W& X1_ = col(1); W& X2_ = col(2); '}
C=['const W& c1 = col(1); const W& c2 = col(2); W r0; r0.crs(c1, c2); W r1; r1.crs(c2, a); W r2; r2.crs(a, c1); ','W r0, r1, r2; r0.crs(b, c); r1.crs(c, a); r2.crs(a, b); ','const W& c1 = b; const W& c2 = c; W r0; r0.crs(c1, c2); W r1; r1.crs(c2, a); W r2; r2.crs(a, c1); ','W& c1 = col(1); W& c2 = col(2); W r0; r0.crs(c1, c2); W r1; r1.crs(c2, a); W r2; r2.crs(a, c1); ']
D=['const SR d = hd(a, r0); ','SR d; vec_st(hd(a, r0), 0, &d.v); ','SR d; a.dt(r0, d); ','UF d_; d_.q = hd(a, r0); struct { V4 v; float get() { return fst(v); } } d; d.v = d_.q; ']
I=['UF u; u.f[0] = 1.0f; const V4 k = vec_splat(vec_madd(u.q, inv_(d.v), ZERO()), 0); ']
M=['muls(a, r0, k); muls(col(1), r1, k); muls(col(2), r2, k); ','muls(a, r0, k); muls(c1, r1, k); muls(c2, r2, k); ','muls(a, r0, k); muls(b, r1, k); muls(c, r2, k); ']
hd=s[:i]; hd=re.sub(r'inline void R3::tr\(\) \{.*?\}\n','TRX\n',hd)
T_=['if (!(e * e * e < __builtin_fabsf(d.get()))) return FAIL_; #tr(); return OK_; ','if (__builtin_fabsf(d.get()) > e * e * e) { #tr(); return OK_; } return FAIL_; ']
for (a,t),(b,f),(c,cr),(d,dd),(m,mm),(n,tt) in itertools.product(enumerate(TRs),enumerate(Ef),enumerate(C),enumerate(D[:3]),enumerate(M),enumerate(T_)):
  if m==1 and c!=3: continue
  tr='inline void R3::tr() { '+pre.get(b,'')+re.sub(r'E\((\d),(\d)\)',f[0],t)+' }'
  h=hd.replace('TRX',tr).replace('inline void crs(','inline void dt(const W& b, struct SR& r) const; inline void crs(',1).replace('struct R3','inline void W::dt(const W& b, SR& r) const { vec_st(hsum(vec_madd(q, b.q, ZERO())), 0, &r.v); }\nstruct R3',1)
  J.append((h+'Rs R3::inv(float e) { '+cr+dd+tt.replace('#',I[0]+mm)+'}\n'+s[e:],(a,b,c,d,m,n)))
print(len(J)); ev(J,out='hp/kp7',top=6); raw(open(S+'/hp/kp7.cpp').read(),n=0,m=60)
