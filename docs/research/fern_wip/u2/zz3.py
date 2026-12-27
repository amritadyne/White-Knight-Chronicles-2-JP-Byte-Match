from alt import *
V=[]
for ct in ('Pq() {} Pq(const Pq& o) : a(o.a), b(o.b) {}',):
 for lp,en in (('int n = t->m_8; for (int i = 0; n != i; i++) {','}'),('int i = 0; int n = t->m_8; while (n != i) {','i++; }'),('int i = 0; int n = t->m_8; if (n != 0) do {','} while (++i != n);'),('int n = t->m_8; for (int i = 0; ; i++) { if (i == n) break;','}'),('int n = t->m_8; for (int i = 0; ; i++) { if (i == n) goto e;','}')):
  for r in ('Pq o; o.b = k; o.a = i; return o;','Pq o; o.a = i; o.b = k; return o;'):
   for rt in ('Pq','Pq*','u32'):
    k='int k = t->m_0;'
    if rt=='Pq*': r2=r.replace('Pq o; ','').replace('o.','o->'); z='*o = g_011bcfec_; return o;'
    elif rt=='u32': r2=r.replace('Pq o; ','').replace('o.','o->').replace('return o','return (u32)o'); z='*o = g_011bcfec_; return (u32)o;'
    else: r2=r; z='return g_011bcfec_;'
    if 'goto' in lp: z='e: '+z
    sg={'Pq':('Pq f(Tb* t)','P2Tb'),'Pq*':('Pq* f(Pq* o, Tb* t)','P2PqP2Tb'),'u32':('u32 f(u32 o_, Tb* t)','jP2Tb')}[rt]
    pre='Pq* o = (Pq*)o_; ' if rt=='u32' else ''
    x='#include "wkc2.h"\nstruct Pq { int a, b; %s }; struct En { int m_0; }; struct Tb { int m_0, m_4, m_8; }; extern "C" { extern Pq g_011bcfec_; }\nstatic En* __attribute__((noinline)) stub_00a612f0(Tb*, u32) { En* r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }\n%s { %sif (t) { %s En* e = stub_00a612f0(t, i); if (!e->m_0) { if (++t->m_0 == 0) t->m_0 = 1; int k = t->m_0; e->m_0 = k; t->m_4++; %s } %s } %s }\n// as ._Z1f%s 00a61398\n'%(ct if rt=='Pq' else '',sg[0],pre,lp,r2,en,z,sg[1])
    V.append(x)
run('00a61398',V,900)
