from alt import *
s=src('00a61ec4')
if 'ps2' in s:
  L=[s.replace('n->m_4 = 0; n->m_0 = n; n->m_4 = *l; if (n->m_4) { n->m_0 = n->m_4->m_0; n->m_4->m_0 = n; }',x) for x in ('n->m_4 = 0; n->m_0 = n; Nd* h = *l; n->m_4 = h; if (h) { n->m_0 = h->m_0; h->m_0 = n; }','n->m_4 = 0; n->m_0 = n; if ((n->m_4 = *l)) { n->m_0 = n->m_4->m_0; n->m_4->m_0 = n; }')]
  L+=[x.replace('n->m_4 = 0; n->m_0 = n;','n->m_4 = 0; n->m_0 = n; n->m_8 = 0;').replace('n->m_8 = 0; ps','ps') for x in L+[s]]
  run('00a61ec4',L,300)
s=src('00a533d4'); run('00a533d4',[s.replace('u8 b = v; p->m_8 = 9;',x) for x in ('u8 b; p->m_8 = 9; b = v;','p->m_8 = 9; u8 b = v;','u8 b[1]; b[0] = v; p->m_8 = 9;','p->m_8 = 9; u8 b[1]; b[0] = v;','p->m_8 = 9; u8 b[1] = { v };','p->m_8 = 9; struct { u8 b; } b; b.b = v;')]+[s.replace('u8 b = v; p->m_8 = 9;','p->m_8 = 9;').replace('&b, 1','&v, 1')],400)
s=src('00a61398')
V=[]
for ct in ('Pq() {} Pq(const Pq& o) : a(o.a), b(o.b) {}','Pq() {} Pq(const Pq& o) { a = o.a; b = o.b; }','Pq() {} Pq(int x, int y) : a(x), b(y) {} ~Pq() {}','Pq(int x, int y) : a(x), b(y) {} Pq(const Pq& o) : a(o.a), b(o.b) {}'):
 for n in ('int n = t->m_8; for (int i = 0; i != n; i++) {','int n = t->m_8; for (int i = 0; i < n; i++) {'):
  for r in ('Pq o; o.b = k; o.a = i; return o;','return Pq(i, k);'):
   for z in ('return g_011bcfec_;','Pq o = g_011bcfec_; return o;'):
    if 'Pq o; ' in r and 'Pq()' not in ct or 'Pq(i' in r and 'int x' not in ct: continue
    x='struct Pq { int a, b; %s };\n'%ct+'\n'.join(l for l in s.split('\n') if 0)
    x='#include "wkc2.h"\nstruct Pq { int a, b; %s }; struct En { int m_0; }; struct Tb { int m_0, m_4, m_8; }; extern "C" { extern Pq g_011bcfec_; }\nstatic En* __attribute__((noinline)) stub_00a612f0(Tb*, u32) { En* r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }\nPq f(Tb* t) { if (t) { %s En* e = stub_00a612f0(t, i); if (!e->m_0) { if (++t->m_0 == 0) t->m_0 = 1; int k = t->m_0; e->m_0 = k; t->m_4++; %s } } } %s }\n// as ._Z1fP2Tb 00a61398\n'%(ct,n,r,z)
    V.append(x)
run('00a61398',V,900)
