from hv1 import *; import itertools
s=open(S+'/hp/ld2.cpp').read(); init('00d8e31c',s); J=[]
AS='As(T* p, int s, int k) : d(p), n(s), c(k | 0x80000000) {}'; assert AS in s
A_=['As(T* p, int s, int k) : d(p), n(s), c(k | 0x80000000) {}','As(T* p, int s, int k) : d(p), n(s) { const int f = 0x80000000; c = k | f; }','As(T* p, int s, int k) : d(p), n(s) { const int f = 0x80000000; const int g = k | f; c = g; }','As(T* p, int s, int k) { const u32 f = 0x80000000; d = p; n = s; c = (int)((u32)k | f); }','As(T* p, int s, int k) : d(p), n(s), c((int)((u32)k | 0x80000000u)) {}','As(T* p, int s, int k) : d(p), n(s), c(k | (int)0x80000000) {}','As(T* p, int s, int k) : d(p), n(s), c(k | 1 << 31) {}','struct FL { int v; FL(int x) : v(x) {} }; As(T* p, int s, int k) : d(p), n(s), c(k | FL(0x80000000).v) {}','As(T* p, int s, int k) : d(p), n(s), c(0) { c = k | 0x80000000; }']
N=['(n + 3 & ~3) / 4']
i=s.index('m_64(v, '); j=s.index(', m_76',i); 
HE=[('m_64(v, %s, %s)'%(N[0],N[0]),''),('m_64(v, rn(n), rn(n))','static inline int rn(int n) { return (n + 3 & ~3) / 4; }'),('m_64(v, rn(4, n) / 4, rn(4, n) / 4)','static inline int rn(int a, int n) { return (n + a - 1) & ~(a - 1); }'),('m_64(v, rn(4, (u32)n) / 4, rn(4, (u32)n) / 4)','static inline int rn(int a, u32 n) { return (n + a - 1) & (0 - a); }'),('m_64(v, rn(4, n) >> 2, rn(4, n) >> 2)','static inline int rn(int a, int n) { return (n + a - 1) & ~(a - 1); }'),('m_64(v, rn<4>(n) / 4, rn<4>(n) / 4)','template <int A> static inline int rn(int n) { const int m = A - 1; return (n + m) & ~m; }'),('m_64(v, rn(4, n) / int(sizeof(int)), rn(4, n) / int(sizeof(int)))','static inline int rn(int a, int n) { return (n + (a - 1)) & (~(a - 1)); }')]
C=['R1(int t) : m_8(0), m_12(t) {}','R1(int t) : m_8(0), m_12(t) { const int z = 0; m_8 = z; }','R1(const int& t) : m_8(0), m_12(t) {}']
R2=['R2(int t, float r) : R1(t), m_16(r) {}','R2(const int& t, float r) : R1(t), m_16(r) {}']
Z=[', m_92(0) {',') {']
for x in itertools.product(range(len(A_)),range(len(HE)),range(3),range(2),range(2)):
  h=HE[x[1]]; t=s[:i]+h[0]+s[j:]
  t=t.replace(AS,A_[x[0]]).replace('template <class T> struct As',h[1]+'\ntemplate <class T> struct As',1).replace(C[0],C[x[2]]).replace(R2[0],R2[x[3]])
  if x[4]: t=t.replace(', m_92(0) {',' { const int z = 0; m_92 = z; ')
  J.append((t,x))
print(len(J)); ev(J,out='hp/ld3',top=5); raw(open(S+'/hp/ld3.cpp').read(),n=0,m=30)
