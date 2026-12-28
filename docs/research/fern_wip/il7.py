from il4 import *
b=open(S+'/hp/il6.cpp').read(); init('00cc5700',b)
xs=re.search(r'struct X \{.*?\n',b).group(0); cx=re.search(r'X::X\(int c, int w, int h\) \{.*?\n',b).group(0); print(xs,cx)
XS=[xs,xs.replace('struct X { AA m_0;','struct X0 { AA m_0; }; struct X : X0 {'),xs.replace('struct X { AA m_0; Ar<char> m_12;','struct X0 { AA m_0; }; struct X1 : X0 { Ar<char> m_12; }; struct X : X1 {'),xs.replace('struct X { AA m_0;','struct X : AA { AA& a0() { return *this; }'),xs.replace('struct X { AA m_0;','struct H0 { AA a; void sz(int k) { a.sz(k); } }; struct X { H0 m_0;'),xs.replace('struct X { AA m_0;','struct H0 : AA { }; struct X { H0 m_0;')]
Q=['AA* q_ = (AA*)(void*)this; q_->sz(w + h); AA& q = *q_;','AA& q = m_0; q.sz(w + h);','m_0.sz(w + h); AA& q = m_0;','AA* const q_ = &m_0; szp(q_, w + h); AA& q = *q_;','union { X* x; AA* a; } u_; u_.x = this; u_.a->sz(w + h); AA& q = *u_.a;','AA& q = m_0; union { AA* x; AA* a; } u_; u_.x = &q; u_.a->sz(w + h);','AA& q = m_0; ((AA*)(unsigned long)(u32)&q)->sz(w + h);','AA& q = m_0; AA* q2 = (AA*)((char*)&q + 0); q2->sz(w + h);','AA& q = m_0; ((AA*)(void*)&q)->sz(w + h);','AA& q = m_0; { AA* const* pp = 0; } szu2(&q, w + h);','AA& q = m_0; szu3((unsigned long)&q, w + h);']
f0=re.search(r'AA\* q_ = .*?AA& q = \*q_;|AA& q = m_0; q.sz.*?;',cx).group(0)
b=b.replace('extern float g_f;','static inline void szu2(void* a, int k) { ((AA*)a)->sz(k); } static inline void szu3(unsigned long a, int k) { ((AA*)a)->sz(k); }\nextern float g_f;',1)
J=[]
for i,x in enumerate(XS):
  for j,q in enumerate(Q):
    y=b.replace(xs,x).replace(f0,q)
    if i==3: y=y.replace('&m_0','&a0()').replace('= m_0;','= a0();').replace('m_0.sz','a0().sz')
    if i==4: y=y.replace('&m_0','&m_0.a').replace('AA& q = m_0;','AA& q = m_0.a;')
    J.append((y,(i,j)))
ev(J,out='hp/il7',top=8); s=open(S+'/hp/il7.cpp').read(); show(s,w=150); raw(s,n=0,m=20)
