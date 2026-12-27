from alt import *
V=[]
for ct in ('Pq() {} Pq(const Pq& o) : a(o.a), b(o.b) {}','Pq() {} ~Pq() {}','Pq() : a(0), b(0) {} Pq(const Pq& o) : a(o.a), b(o.b) {}'):
 for lp,en in (('int n = t->m_8; for (int i = 0; i != n; i++) {','}'),('int n = t->m_8; for (int i = 0; i < n; i++) {','}'),('int n = t->m_8; for (int i = 0; ; i++) { if (i == n) break;','}'),('int i; int n = t->m_8; for (i = 0; i != n; i++) {','}'),('for (int i = 0, n = t->m_8; i != n; i++) {','}')):
  for r in ('o.b = k; o.a = i; return o;','o.a = i; o.b = k; return o;'):
   for z in ('o = g_011bcfec_; return o;','return g_011bcfec_;'):
    x='#include "wkc2.h"\nstruct Pq { int a, b; %s }; struct En { int m_0; }; struct Tb { int m_0, m_4, m_8; }; extern "C" { extern Pq g_011bcfec_; }\nstatic En* __attribute__((noinline)) stub_00a612f0(Tb*, u32) { En* r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }\nPq f(Tb* t) { Pq o; if (t) { %s En* e = stub_00a612f0(t, i); if (!e->m_0) { if (++t->m_0 == 0) t->m_0 = 1; int k = t->m_0; e->m_0 = k; t->m_4++; %s } %s } %s }\n// as ._Z1fP2Tb 00a61398\n'%(ct,lp,r,en,z)
    V.append(x)
run('00a61398',V,700)
s=src('00a61ba4'); V=[]
base=re.search(r'char\* c =.*?p->m_0 = sz;|Nd\* c = \(Nd\*\).*?p->m_0 = sz;',s)[0]
for f in ('static inline void lk(char* c, u32 sz, int n) { Nd* v = 0; for (int i = 0; i < n; i++) { Nd* q = (Nd*)c; q->m_0 = v; q->m_4 = 0; if (v) v->m_4 = q; v = q; c += sz + 12; } }','static inline void lk(char* c, u32 sz, int n) { Nd* v = 0; for (int i = 0; i < n; i++) { Nd* q = (Nd*)c; q->m_0 = v; q->m_4 = 0; if (v) v->m_4 = q; v = q; c = (char*)(q + 1) + sz; } }',
 'static inline void lk(char* c, u32 sz, int n) { for (int i = 0; i < n; i++) { Nd* q = (Nd*)c; Nd* v = i ? (Nd*)(c - sz - 12) : 0; q->m_0 = v; q->m_4 = 0; if (v) v->m_4 = q; c += sz + 12; } }'):
 for al in ('void* x;','void* x __attribute__((aligned(16)));'):
  for se in ('','u32 z2 = sz; '):
   for q in ('p->m_24 = (Nd*)(p + 1); lk((char*)(p + 1), sz, n); p->m_0 = sz;','char* c = (char*)(p + 1); p->m_24 = (Nd*)c; lk(c, sz, n); p->m_0 = sz;','p->m_24 = (Nd*)(p + 1); lk((char*)p->m_24, sz, n); p->m_0 = sz;'):
    x=s.replace(base,q).replace('void* x;',al).replace('int f(Pl**',f+'\nint f(Pl**')
    if se: x=x.replace('p->m_0 = sz','p->m_0 = z2').replace('u32 st =',se+'u32 st =')
    V.append(x)
run('00a61ba4',V,1200)
