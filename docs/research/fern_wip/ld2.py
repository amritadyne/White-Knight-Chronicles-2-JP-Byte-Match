from hv1 import *; import itertools
s=open(S+'/hp/ld1.cpp').read(); init('00d8e31c',s); J=[]
AS='template <class T> struct As { T* d; int n; int c; As(T* p, int s, int k) : d(p), n(s), c(k | 0x80000000) {} };'; assert AS in s
i=s.index('R3::R3('); j=s.index('// as',i); print(s[i:j]); BD=s[s.index(', m_92(0) {',i)+11:j].strip()[:-1]
A_=[AS,AS.replace('c(k | 0x80000000)','c(0x80000000 | k)'),AS.replace(': d(p), n(s), c(k | 0x80000000) {}','{ d = p; n = s; c = k | 0x80000000; }'),AS.replace('int s, int k','const int& s, const int& k')]
R=[('struct R1 : R0 { int m_8, m_12; R1(int t) : m_8(0), m_12(t) {}',)]
R1=[R[0][0],'struct R1 : R0 { int m_8, m_12; R1(int t) : m_12(t) { m_8 = 0; }','enum TY { T0, T6 = 6 }; struct R1 : R0 { u32 m_8; TY m_12; R1(int t) : m_8(0), m_12((TY)t) {}']
NE=['(n + 3 & ~3) / 4','((n + 3) & ~3) >> 2','((n + 3 & ~3)) / 4']
IN=['m_64(v, N, N), m_76(n), m_80(p, np, np), m_92(0) { ','m_64(v, N, N), m_80(p, np, np) { m_76 = n; m_92 = 0; ','m_64(v, N, N), m_76(n), m_80(p, np, np) { m_92 = 0; ','m_64(v, N, N), m_80(p, np, np) { m_92 = 0; m_76 = n; ']
TM=['','W t; ','UF hh; ']
SMX=re.search(r'static inline void sm\(W& o, float f\) \{.*?\}\n',s)[0]
SS=[SMX,'static inline void sm(W& o, const float& f) { o.q = vec_madd(o.q, sp(f), ZERO()); }\n','static inline W sw(float f) { W r; setall(r, f); return r; } static inline void sm(W& o, float f) { o.mul4(o, sw(f)); }\n','static inline SR sw(float f) { return SR(sp(f)); } static inline void sm(W& o, float f) { muls(o, o, sw(f).v); }\n','static inline void sm(W& o, float f) { SR r; r.v = sp(f); muls(o, o, r.v); }\n','static inline void sm(W& o, float f) { W r; setall(r, f); o.mul4(o, r); }\n']
for x in itertools.product(range(4),range(3),range(2),range(4),range(3),range(6)):
  t=s[:i]+'R3::R3(char* v, int n, char* p, int np, const Aa& a, float r) : R2(6, r), '+IN[x[3]].replace('N',NE[x[2]])+TM[x[4]]+BD+' }\n'+s[j:]
  J.append((t.replace(AS,A_[x[0]]).replace(R[0][0],R1[x[1]]).replace(SMX,SS[x[5]]),x))
print(len(J)); ev(J,out='hp/ld2',top=4); raw(open(S+'/hp/ld2.cpp').read(),n=0,m=60)
