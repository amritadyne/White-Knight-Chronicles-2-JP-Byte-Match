from hv1 import *; from cds import *; import itertools
b=open(S+'/hp/fx_00fd5730.cpp').read(); init('00fd5730',b)
rr='void rr(int k, int s) __asm__("fn_010571c4");'
RR=[rr,'static void rq(void* a, int k, int s) __asm__("fn_010571c4"); void rr(int k, int s) { rq(this, k, s); }','static void rq(unsigned long a, int k, int s) __asm__("fn_010571c4"); void rr(int k, int s) { rq((unsigned long)this, k, s); }']
RS=re.search(r'void rs\(\) \{ const int k = mxx.*?\} \};\n',b,re.S).group(0)
Q='{ Nd& q = *(Nd*)a.d; q.m_4 = 0;  q.m_0 = 0x7fffffff; } ((Nd*)a.d)[0].m_0 = 0x7fffffff; ((Nd*)a.d)[1].m_0 = 0x7fffffff;'; assert Q in RS
QS=[Q]+[Q.replace('{ Nd& q = *(Nd*)a.d; q.m_4 = 0;  q.m_0 = 0x7fffffff; }',x) for x in ('{ Nd& q = *(Nd*)a.d; q.m_0 = 0x7fffffff; q.m_4 = 0; }','((Nd*)a.d)[0].st(0x7fffffff, 0);','((Nd*)a.d)[0].st2(0x7fffffff, 0);','((Nd*)a.d)->m_4 = 0; ((Nd*)a.d)->m_0 = 0x7fffffff;','{ Nd t; t.m_0 = 0x7fffffff; t.m_4 = 0; *(Nd*)a.d = t; }','{ Nd t; t.m_4 = 0; t.m_0 = 0x7fffffff; ((Nd*)a.d)[0] = t; }','((Nd*)a.d)[0] = Nd_(0x7fffffff, 0);')]
b0=b.replace('struct Nd { int m_0, m_4; };','struct Nd { int m_0, m_4; void st(int x, int y) { m_4 = y; m_0 = x; } void st2(int x, int y) { m_0 = x; m_4 = y; } }; static inline Nd Nd_(int x, int y) { Nd t; t.m_0 = x; t.m_4 = y; return t; }')
AA_=['Ca& a = m_0;','Ca* const ap = &m_0; Ca& a = *ap;','union { Ca* x; Ca* y; } u_; u_.x = &m_0; Ca& a = *u_.y;']
J=[(b0.replace(rr,r).replace(Q,q).replace('Ca& a = m_0; a.ss(k, 8);',x+' a.ss(k, 8);').replace('a.ss(k, 8);',y),(i,j,k,l)) for i,r in enumerate(RR) for j,q in enumerate(QS) for k,x in enumerate(AA_) for l,y in enumerate(['a.ss(k, 8);','a.rv(k, 8); a.n = k;','m_0.ss(k, 8);'])]
ev(J,out='hp/im1',top=6); raw(open(S+'/hp/im1.cpp').read(),n=1,m=24)
b=open(S+'/hp/fx_00d15d30.cpp').read(); init('00d15d30',b)
i=b.index('struct hkResourceMap {'); j=b.index('hkContainerResourceMap(Rc* c);'); print(b[i:j+160])
