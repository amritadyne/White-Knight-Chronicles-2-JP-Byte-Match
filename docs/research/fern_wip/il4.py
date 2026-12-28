from il3 import *
b=open(S+'/hp/il3.cpp').read(); init('00cc5700',b)
rs='void rs(int n, int s) __asm__("fn_00c86700");'
RS=['static void rs_(void* a, int n, int s) __asm__("fn_00c86700"); void rs(int n, int s) { rs_(this, n, s); }','static void rs_(unsigned long a, int n, int s) __asm__("fn_00c86700"); void rs(int n, int s) { rs_((unsigned long)this, n, s); }']
cx=re.search(r'X::X\(int c, int w, int h\) \{.*?\n',b).group(0); print(cx)
base='X::X(int c, int w, int h) { g_f = 1.5f; m_12.rv(c); m_32 = "Physics"; %s m_12.n = 0; %s %s }\n'
A=['AA& q = m_0; q.sz(w + h);','AA* const q_ = &m_0; q_->sz(w + h); AA& q = *q_;','((AA&)*(AA*)(u32)&m_0).sz(w + h); AA& q = m_0;','AA* q_ = (AA*)(void*)this; q_->sz(w + h); AA& q = *q_;','szf(m_0, w + h); AA& q = m_0;','szf(*(AA*)(void*)this, w + h); AA& q = m_0;','AA& q = m_0; szp(&q, w + h);','AA& q = m_0; szp((AA*)(unsigned long)&q, w + h);','AA& q = m_0; q.sz(h + w);']
B=['m_28 = h; m_24 = w;','m_24 = w; m_28 = h;','set(w, h);']
C=['for (int i = 0; i < q.n; i++) q[i].n = 0;','{ for (int i = 0; i < q.n; ++i) q.d[i].n = 0; }','for (int i = 0; i < m_0.n; i++) m_0[i].n = 0;','for (int i = 0; i < q.n; i++) { A3& e = q[i]; e.n = 0; }']
b=b.replace('extern float g_f;','static inline void szf(AA& a, int k) { a.sz(k); } static inline void szp(AA* a, int k) { a->sz(k); }\nextern float g_f;',1)
cn=re.search(r'static void cn\(.*?rx\(',b); 
sz=re.search(r'  void sz\(int k\) \{.*?n = k; \} \};\n',b,re.S).group(0); print(sz)
SZs=[sz.replace('const int o = n; if','int o = n; if'),sz.replace('(((const Pq*)this)->cap() < w)','(0 < w)'),sz.replace('if (k < o) {','if (k < n) {'),sz.replace('const int o = n;','const int& o = n;'),sz.replace('void sz(int k) {','void sz(int k) { szu(*this, k); } static void szu(AA& a, int k) {')]
SZs=[x for x in SZs[:4]]
SZs+=[sz.replace('if (k < o) {','const int m_ = k - o; if (k < o) {'),sz.replace('n = o; for (int i = 0; i < o;','n = o; const int o2 = o; for (int i = 0; i < o2;')]
if __name__=='__main__':
  s=cds('00cc5700',b,[('rs',rs,RS),('sz',sz,SZs),('cx',cx,[base%(x,y,z) for x in A for y in B for z in C])],secs=95,out='hp/il4'); show(s,w=150); raw(s,n=0,m=20)
