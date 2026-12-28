from hv1 import *; from pm import PM2 as A; import itertools,random
s=A+'''CC
static inline V4 hs4(V4 d) { const V4 e = vec_add(d, vec_sld(d, d, 8)); return vec_add(e, vec_sld(e, e, 4)); }
static inline V4 rs(V4 l) { RS }
struct Q : W { inline V4 l4() const { return hs4(vec_madd(q, q, ZERO())); } inline void n1() { N1 } };
struct Qs { W t; Q r; W s; };
static inline void n4(Q& a, Q& b, Q& c, Q& d) { N4 }
void f(Qs* p, int n) { BD }
// as ._Z1fP2Qsi 00f7c428
'''
hx='extern const float hf_[4] __asm__("lbl_0120e230"); static inline V4 half_() { return *(const V4*)hf_; }'; ox='static inline V4 one_() { const V4 z = {1.0f,1.0f,1.0f,1.0f}; return z; }'; assert hx in s and ox in s
HX=[hx,'extern const V4 hh_ __asm__("lbl_0120e230"); static inline V4 half_() { return hh_; }','extern V4 hh_ __asm__("lbl_0120e230"); static inline V4 half_() { return hh_; }']
OX=[ox,'extern const float of_[4] __asm__("lbl_0120e1d0"); static inline V4 one_() { return *(const V4*)of_; }','extern const V4 oo_ __asm__("lbl_0120e1d0"); static inline V4 one_() { return oo_; }']
RS=['const V4 r = vec_rsqrte(l); const V4 rr = vec_madd(r, r, ZERO()); const V4 h = vec_madd(r, half_(), ZERO()); return vec_madd(vec_nmsub(l, rr, one_()), h, r);']
N1=['muls(*this, *this, vec_splat(isq(l4()), 0));','const V4 k = vec_splat(isq(l4()), 0); q = vec_madd(q, k, ZERO());']
SR=[0,1,2]
L=['UF l; '+''.join('l.f[%d] = fst(%s.l4()); '%(i,c) for i,c in enumerate('abcd'))+'const V4 k = rs(l.q); ','W l; '+''.join('l.at(%d) = fst(%s.l4()); '%(i,c) for i,c in enumerate('abcd'))+'const V4 k = rs(l.q); ','W l; float* p = (float*)&l; '+''.join('p[%d] = fst(%s.l4()); '%(i,c) for i,c in enumerate('abcd'))+'const V4 k = rs(l.q); ','W l; l.set4(fst(a.l4()), fst(b.l4()), fst(c.l4()), fst(d.l4())); const V4 k = rs(l.q); ','W l; '+''.join('{ const float x = fst(%s.l4()); l.at(%d) = x; } '%(c,i) for i,c in enumerate('abcd'))+'W k_; k_.q = rs(l.q); const V4 k = k_.q; ']
M=[''.join('muls(%s, %s, vec_splat(k, %d)); '%(c,c,i) for i,c in enumerate('abcd')),''.join('%s.q = vec_madd(%s.q, vec_splat(k, %d), ZERO()); '%(c,c,i) for i,c in enumerate('abcd')),'const V4 k0 = vec_splat(k, 0), k1 = vec_splat(k, 1), k2 = vec_splat(k, 2), k3 = vec_splat(k, 3); '+''.join('muls(%s, %s, k%d); '%(c,c,i) for i,c in enumerate('abcd'))]
C='n4(s[0].r, s[1].r, s[2].r, s[3].r); s += 4; '
B=['int m = n / 4; Qs* s = p; for (int i = 0; i < m; i++) { C} for (int i = m * 4; i < n; i++) { s->r.n1(); s++; }',
 'const int m = n / 4; Qs* s = p; for (int i = m; i != 0; i--) { C} for (int j = n - m * 4; j != 0; j--) { s->r.n1(); s++; }',
 'const int m = n / 4; Qs* s = p; for (int i = m; i != 0; i--) { C} s = p + m * 4; for (int j = n - m * 4; j != 0; j--) { s->r.n1(); s++; }',
 'const int m = n / 4; { Qs* s = p; for (int i = m; i != 0; i--) { C} } { Qs* s = p + m * 4; for (int j = n - m * 4; j != 0; j--) { s->r.n1(); s++; } }',
 'const int m = n / 4; { Qs* s = p; for (int i = m; i != 0; i--) { C} } { Qs* s = p + m * 4; int j = n - m * 4; while (j != 0) { s->r.n1(); s++; j--; } }',
 'const int m = n / 4; { Qs* s = p; int i = m; while (i != 0) { C i--; } } p += m * 4; { Qs* s = p; int j = n - m * 4; while (j != 0) { s->r.n1(); s++; j--; } }']
B+=['const int m = n / 4; Qs* s = p; for (int i = m; i != 0; i--) { C} s = p; s += m * 4; for (int j = n - m * 4; j != 0; j--) { s->r.n1(); s++; }','const int m = n / 4; { Qs* s = p; for (int i = m; i != 0; i--) { C} } p = p + m * 4; for (int j = n - m * 4; j != 0; j--) { p->r.n1(); p++; }','const int m = n / 4; { Qs* s = p; for (int i = m; i != 0; i--) { C} } Qs* t = p + m * 4; for (int j = n - m * 4; j != 0; j--) { t->r.n1(); t++; }','const int m = n / 4; { Qs* s = p; for (int i = m; i != 0; i--) { C} } Qs* t = &p[m * 4]; for (int j = n - m * 4; j != 0; j--) { t[0].r.n1(); t++; }','const int m = n / 4; Qs* t = p; { Qs* s = p; for (int i = m; i != 0; i--) { C} } t += m * 4; for (int j = n - m * 4; j != 0; j--) { t->r.n1(); t++; }','const int m = n / 4; Qs* s = p; for (int i = m; i != 0; i--) { n4(s[0].r, s[1].r, s[2].r, s[3].r); s = s + 4; } Qs* const t = s; for (int j = 0; j != n - m * 4; j++) t[j].r.n1();','const int m = n / 4; Qs* s = p; int i; for (i = m; i != 0; i--) { C} for (i = n - m * 4; i != 0; i--) { s->r.n1(); s++; }']
OP=[range(3),range(3),range(2),range(len(L)),range(3),range(len(B))]
init('00f7c428',s.replace('CC','').replace('RS','').replace('N1','',1).replace('N4','').replace('BD',''))
def mk(x): return s.replace(hx,'').replace(ox,HX[x[0]]+OX[x[1]]).replace('CC','').replace('{ RS }','{ '+RS[0]+' }').replace('{ N1 }','{ '+N1[x[2]]+' }').replace('{ N4 }','{ '+L[x[3]]+M[x[4]]+'}').replace('BD',B[x[5]].replace('C}',C+'}').replace(' C ',' '+C)).replace('inline void setf(','inline void set4(float x, float y, float z, float w) { at(0) = x; at(1) = y; at(2) = z; at(3) = w; } inline void setf(',1)
OP[0]=[1]; OP[1]=[2]; X=list(itertools.product(*OP)); random.seed(1); random.shuffle(X)
R=ev([(mk(x),x) for x in X[:350]],out='hp/lc1',top=4); raw(open(S+'/hp/lc1.cpp').read(),n=0,m=60)
