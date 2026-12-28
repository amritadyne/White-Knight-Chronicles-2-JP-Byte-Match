from hv1 import *; import itertools
s=open(S+'/hp/kp9.cpp').read(); init('00cc0700',s); J=[]
i=s.index('Rs R3::inv(float e) {'); e=s.index('// as'); h=s[:i]
C=[('c1','c2'),('col(1)','col(2)')]
CR=['const W& c1 = col(1); const W& c2 = col(2); W r0; r0.crs(X1, X2); W r1; r1.crs(X2, X0); W r2; r2.crs(X0, X1); ','const W& c1 = col(1); const W& c2 = col(2); const W& c0 = col(0); W r0; r0.crs(X1, X2); W r1; r1.crs(X2, X0); W r2; r2.crs(X0, X1); ','const W& c0 = col(0); const W& c1 = col(1); const W& c2 = col(2); W r0; r0.crs(X1, X2); W r1; r1.crs(X2, X0); W r2; r2.crs(X0, X1); ','const W& c1 = col(1); const W& c2 = col(2); W r0, r1, r2; r0.crs(X1, X2); r1.crs(X2, X0); r2.crs(X0, X1); ','const W& c1 = col(1); const W& c2 = col(2); W r2, r1, r0; r2.crs(X0, X1); r1.crs(X2, X0); r0.crs(X1, X2); ']
DD=['const SR d = hd(Y, r0); ','SR d; d.v = hd(Y, r0); ','const float ad; ']
TT=['if (!(e * e * e < __builtin_fabsf(d.get()))) return FAIL_; ','const float e3 = e * e * e; if (!(e3 < __builtin_fabsf(d.get()))) return FAIL_; ','const float ad = __builtin_fabsf(d.get()); if (!(ad > e * e * e)) return FAIL_; ','if (!(__builtin_fabsf(d.get()) > (e * e) * e)) return FAIL_; ']
U=['UF u; u.f[0] = 1.0f; const V4 k = vec_splat(vec_madd(u.q, inv_(d.v), ZERO()), 0); ','const V4 iv = inv_(d.v); UF u; u.f[0] = 1.0f; const V4 k = vec_splat(vec_madd(u.q, iv, ZERO()), 0); ','const SR k_ = dv(1.0f, d); const V4 k = vec_splat(k_.v, 0); ','SR o1; o1.set(1.0f); const V4 k = vec_splat(vec_madd(o1.v, inv_(d.v), ZERO()), 0); ']
M=['muls(col(0), r0, k); muls(col(1), r1, k); muls(col(2), r2, k); ','muls(a, r0, k); muls(col(1), r1, k); muls(col(2), r2, k); ','W& w0 = a; muls(w0, r0, k); W& w1 = col(1); muls(w1, r1, k); W& w2 = col(2); muls(w2, r2, k); ']
h=h.replace('struct SR { V4 v; SR() {}','struct SR { V4 v; SR() {} inline void set(float f) { ((UF&)v).f[0] = f; }')
h=h.replace('static inline V4 hd(','static inline SR dv(float a, const SR& d) { UF u; u.f[0] = a; return SR(vec_madd(u.q, inv_(d.v), ZERO())); }\nstatic inline V4 hd(',1)
for (a,c),(b,cr),(x,x0),(d,dd),(f,t),(g,u),(m,mm) in itertools.product(enumerate(C),enumerate(CR),enumerate(['a','c0','(*this).a']),enumerate(DD[:2]),enumerate(TT),enumerate(U),enumerate(M)):
  if x==2 or (x==1)!=('c0 =' in cr): continue
  if m==1 and x: continue
  b_=cr.replace('X1',c[0]).replace('X2',c[1]).replace('X0',x0)+dd.replace('Y',x0)+t+u+mm+'tr(); return OK_; '
  J.append((h+'Rs R3::inv(float e) { '+b_+'}\n'+s[e:],(a,b,x,d,f,g,m)))
print(len(J)); ev(J,out='hp/kq1',top=6); raw(open(S+'/hp/kq1.cpp').read(),n=0,m=70)
