from ig1 import *
b=rp(('long long g(','u64 g('),('const Ti* t = (const Ti*)(int)m_28.g(m_16.gv(i), 0); if (t && t->m_8) t->m_8(m_16.gk(i));','const u64 t = m_28.g(m_16.gv(i), 0); if (t && ((const Ti*)(u32)t)->m_8) ((const Ti*)(u32)t)->m_8(m_16.gk(i));'),
('void de(void* p, int n, int cls)','void de(void* p, int n, u32 cls)'),('struct Ch { void* p; int n; int c; }','struct Ch { void* p; int n; u32 c; }'),
('for (int i = 0; i < m_52.n; i++) h->fst(m_52[i]); for (int i = 0; i < m_64.n; i++) h->de(m_64[i].p, m_64[i].n, m_64[i].c);','fa(h, m_52); fb(h, m_64);'),
(' void f1()',' static void fa(TN* h, Ar<void*>& a) { for (int i = 0; i < a.n; i++) h->fst(a[i]); } static void fb(TN* h, Ar<Ch>& a) { for (int i = 0; i < a.n; i++) h->de(a[i].p, a[i].n, a[i].c); }\n void f1()'))(t)
w1=b.replace('struct W : RO {','struct W0 : RO { virtual ~W0() {} virtual void w0(); }; struct W : W0 {')
w2=b.replace('struct W : RO {','struct W0 : BO { int p4; virtual ~W0() {} virtual void w0(); }; struct W : W0 {')
w3=b.replace('struct W : RO {','struct W0 : BO { int p4; int m_8; void* m_12; virtual ~W0() {} virtual void w0(); }; struct W : W0 {').replace('int m_8; void* m_12; Pm','Pm')
w4=b.replace('struct W : RO {','struct W : BO { int p4;')
if __name__=='__main__':
  init('00d11bc0',b); J=[(b,'b'),(w1,'w1'),(w2,'w2'),(w3,'w3'),(w4,'w4')]
  J+=[(x.replace('template <class T> struct Rp { T* p; ~Rp() { if (p) p->remr(); p = 0; } };','template <class T> struct Rp { T* p; ~Rp() { rl(); } void rl() { if (p) p->remr(); p = 0; } };'),n+'r') for x,n in J]
  ev(J,out='hp/ig2'); s=open(S+'/hp/ig2.cpp').read(); show(s); raw(s,n=0,m=50)
