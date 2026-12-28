from hv1 import *; from pm import PM as A; import itertools
A+='''static inline V4 one_() { const V4 z = {1.0f,1.0f,1.0f,1.0f}; return z; }
struct SR { V4 v; SR() {} SR(V4 q) : v(q) {} SR(const SR& o) : v(o.v) {} inline float get() const { return fst(v); } };
static inline V4 inv_(V4 d) { const V4 i = vec_re(d); return vec_madd(vec_nmsub(i, d, one_()), i, i); }
static inline V4 inv2_(V4 d) { V4 i = vec_re(d); i = vec_madd(vec_nmsub(i, d, one_()), i, i); return i; }
static inline V4 hd(const W& a, const W& b) { return hsum(vec_madd(a.q, b.q, ZERO())); }
static inline void muls(W& o, const W& a, V4 k) { o.q = vec_madd(a.q, k, ZERO()); }
static inline void set4(W& o, float a, float b, float c, float d) { float* p = (float*)&o; p[0] = a; p[1] = b; p[2] = c; p[3] = d; }
'''
w=sys.argv[1]
if w=='i':
  s=A+'''struct R3 : M3 { inline float& e(int r, int c) { return col(c).at(r); } inline void tr(); int inv(float e); };
inline void sw(float& a, float& b) { const float t = a; a = b; b = t; }
TR
int R3::inv(float e) { BODY }
// as ._ZN2R33invEf 00cc0700
'''
  init('00cc0700',s.replace('BODY','').replace('TR',''))
  TR=['inline void R3::tr() { float t; t = e(0,1); e(0,1) = e(1,0); e(1,0) = t; t = e(0,2); e(0,2) = e(2,0); e(2,0) = t; t = e(1,2); e(1,2) = e(2,1); e(2,1) = t; }',
  'inline void R3::tr() { float t; t = e(1,0); e(1,0) = e(0,1); e(0,1) = t; t = e(2,0); e(2,0) = e(0,2); e(0,2) = t; t = e(2,1); e(2,1) = e(1,2); e(1,2) = t; }',
  'inline void R3::tr() { sw(e(0,1), e(1,0)); sw(e(0,2), e(2,0)); sw(e(1,2), e(2,1)); }','inline void R3::tr() { sw(e(1,0), e(0,1)); sw(e(2,0), e(0,2)); sw(e(2,1), e(1,2)); }']
  C=[('','a','b','c'),('','a','col(1)','col(2)'),('const W& c1 = col(1); const W& c2 = col(2); ','a','c1','c2'),('const W& c0 = col(0); const W& c1 = col(1); const W& c2 = col(2); ','c0','c1','c2'),('W& c0 = a; W& c1 = b; W& c2 = c; ','c0','c1','c2')]
  D=['const SR d = hd(X, r0); ','const SR d = hd(r0, X); ']
  T=['if (e * e * e >= __builtin_fabsf(d.get())) return 1; ','const float ad = __builtin_fabsf(d.get()); if (ad <= e * e * e) return 1; ','if (__builtin_fabsf(d.get()) <= e * e * e) return 1; ']
  I=['UF u; u.f[0] = 1.0f; const V4 k = vec_splat(vec_madd(u.q, inv_(d.v), ZERO()), 0); ','UF u; u.f[0] = 1.0f; const V4 iv = inv_(d.v); const V4 k = vec_splat(vec_madd(u.q, iv, ZERO()), 0); ','UF u; const V4 iv = inv2_(d.v); u.f[0] = 1.0f; const V4 k = vec_splat(vec_madd(u.q, iv, ZERO()), 0); ']
  M=['muls(a, r0, k); muls(b, r1, k); muls(c, r2, k); ','muls(col(0), r0, k); muls(col(1), r1, k); muls(col(2), r2, k); ','muls(a, r0, k); muls(col(1), r1, k); muls(col(2), r2, k); ']
  J=[]
  for (i,t),(j,c),(k,d),(l,q),(m,v),(n,u) in itertools.product(enumerate(TR),enumerate(C),enumerate(D),enumerate(T),enumerate(I),enumerate(M)):
    b=c[0]+'W r0; r0.crs(%s, %s); W r1; r1.crs(%s, %s); W r2; r2.crs(%s, %s); '%(c[2],c[3],c[3],c[1],c[1],c[2])+d.replace('X',c[1])+q+v+u+'tr(); return 0; '
    J.append((s.replace('TR',t).replace('BODY',b),(i,j,k,l,m,n)))
else:
  s=A+'''struct R3 : M3 { SR det() const; };
SR R3::det() const { BODY }
// as ._ZNK2R33detEv 00cc0904
'''
  init('00cc0904',s.replace('BODY','')); J=[]
  C=[('','a','b','c'),('const W& c1 = col(1); const W& c2 = col(2); ','a','c1','c2'),('const W& c0 = col(0); const W& c1 = col(1); const W& c2 = col(2); ','c0','c1','c2'),('','a','col(1)','col(2)')]
  R=['W r[3]; GET(r[0],0) GET(r[1],1) GET(r[2],2) W x; x.crs(r[1], r[2]); ','W u, v, w; GET(u,0) GET(v,1) GET(w,2) W x; x.crs(v, w); ','W u; GET(u,0) W v; GET(v,1) W w; GET(w,2) W x; x.crs(v, w); ','W w, v, u; GET(u,0) GET(v,1) GET(w,2) W x; x.crs(v, w); ','M3 r; GET(r.a,0) GET(r.b,1) GET(r.c,2) W x; x.crs(r.b, r.c); ']
  G=['set4(@, %s.at(#), %s.at(#), %s.at(#), 0.0f); ','{ UF& o = (UF&)@; o.f[0] = %s.at(#); o.f[1] = %s.at(#); o.f[2] = %s.at(#); o.i[3] = 0; } ','UF u#_; u#_.f[0] = %s.at(#); u#_.f[1] = %s.at(#); u#_.f[2] = %s.at(#); u#_.f[3] = 0.0f; @.q = u#_.q; ','@.at(0) = %s.at(#); @.at(1) = %s.at(#); @.at(2) = %s.at(#); @.at(3) = 0; ']
  E=['return SR(hd(U, x)); ','return hd(x, U); ','SR o; o.v = hd(U, x); return o; ']
  for (i,c),(j,r),(k,g),(l,e) in itertools.product(enumerate(C),enumerate(R),enumerate(G),enumerate(E)):
    b=c[0]+re.sub(r'GET\(([^,]*),(\d)\)',lambda m:(g%c[1:]).replace('@',m[1]).replace('#',m[2]),r)+e.replace('U',{0:'r[0]',4:'r.a'}.get(j,'u'))
    J.append((s.replace('BODY',b),(i,j,k,l)))
print(len(J)); ev(J,out='hp/kp1'+w,top=5); raw(open(S+'/hp/kp1%s.cpp'%w).read(),n=0,m=40)
