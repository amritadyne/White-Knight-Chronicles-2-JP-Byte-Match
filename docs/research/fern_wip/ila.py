from il1 import *
b=open(S+'/hp/il9.cpp').read(); init('00cc5700',b)
cx=re.search(r'X::X\(int c, int w, int h\) \{.*?\n',b).group(0); o='m_12.n = 0; m_28 = h; m_24 = w;'; assert o in cx
P3=['m_12.n = 0;','m_28 = h;','m_24 = w;']
J=[]
for p in itertools.permutations(P3): J.append((b.replace(o,' '.join(p)),p))
for r in ('m_12.ss0(0);','clr_(m_12);','m_12.n = (int)0.0f;','{ Ar<char>& e_ = m_12; e_.n = 0; }'):
  for p in itertools.permutations([r]+P3[1:]): J.append((b.replace(o,' '.join(p)).replace('void ss(int k) {','void ss0(int k) { n = k; } void ss(int k) {').replace('struct X0','template <class T> static inline void clr_(Ar<T>& a) { a.n = 0; }\nstruct X0',1),p))
for r in ('m_28 = h; m_24 = w;','m_24 = w; m_28 = h;'):
  J.append((b.replace(o,'set(w, h); m_12.n = 0;'),'s')); J.append((b.replace(o,'m_12.n = 0; set(w, h);'),'s2'));J.append((b.replace(o,'m_12.n = 0; { const int w_ = w, h_ = h; m_28 = h_; m_24 = w_; }'),'s3'))
J.append((b.replace(o,'m_12.n = 0; { int* const p_ = &m_24; p_[1] = h; p_[0] = w; }'),'arr')); J.append((b.replace(o,'').replace('AA& q = *u_.a;','AA& q = *u_.a; '+o),'aft'))
J.append((b.replace(o,'m_12.n = 0; m_28 = h; m_24 = w;').replace('for (int i = 0; i < q.n; i++) q[i].n = 0;','cl2(q);').replace('struct X0','static inline void cl2(AA& a) { for (int i = 0; i < a.n; i++) a[i].n = 0; }\nstruct X0',1),'cl2'))
ev(J,out='hp/ila',top=6)
s=open(S+'/hp/ila.cpp').read(); raw(s,n=1,m=20)
