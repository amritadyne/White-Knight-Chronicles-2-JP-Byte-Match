from hv1 import *; import itertools
s=open(S+'/hp/kl1a.cpp').read(); init('00cc0ca4',s); print(s[s.index('int f_('):][:900]); J=[]
nc='inline W& col(int i) { return (&a)[i]; }'; cc='inline const W& col(int i) const { return (&a)[i]; }'
N=[nc,'inline W& col(int i) { W* p = &a; p += i; return *p; }','inline W& col(int i) { return *(W*)((char*)this + 16 * i); }','inline W& col(int i) { return *(&a + i); }','inline W& col(int i) { return ((W*)this)[i]; }']
Cc=[x.replace('W& col(int i)','const W& col(int i) const').replace('W* p','const W* p').replace('(W*)','(const W*)').replace('(char*)','(const char*)') for x in N]
Sg=['','sg']
E0='const V4 d = vec_andc(vec_sub(q, b.q), (V4)sg); U4 m = (U4)vec_cmpge(sp(t), d); m = vec_or(mk[14], m); return vec_all_eq(m, (U4)vec_splat_s32(-1));'; print(E0 in s)
Es=[E0,E0.replace('mk[14]','mk14_.v[14]'),E0.replace('return vec_all_eq(m, (U4)vec_splat_s32(-1))','return vec_all_eq(m, (U4)vec_splat_s32(-1)) != 0'),'W d; d.sub(*this, b); d.abs_(); Cq c; c.le(d, sp(t)); return c.all3();','Cq c; { W d; d.sub(*this, b); d.abs_(); c.le(d, sp(t)); } return c.all3();']
X='struct Cq { U4 m; inline void le(const struct W& a, V4 e); inline bool all3() const { return vec_all_eq(vec_or(mk[14], m), (U4)vec_splat_s32(-1)); } }; struct Tb { U4 v[16]; }; extern const Tb mk14_;\n'
for (a,n),(b,c),(e,E) in itertools.product(enumerate(N),enumerate(Cc),enumerate(Es)):
  t=s.replace(nc,n).replace(cc,c).replace(E0,E).replace('struct W; union UF','struct W; '+'union UF').replace('struct W { V4 q; W() {}',X+'struct W { V4 q; inline void abs_() { q = vec_andc(q, (V4)sg); } W() {}').replace('struct M3 {','inline void Cq::le(const W& a, V4 e) { m = (U4)vec_cmpge(e, a.q); }\nstruct M3 {')
  J.append((t,(a,b,e)))
ev(J,out='hp/km1',top=8); raw(open(S+'/hp/km1.cpp').read(),n=0,m=50)
