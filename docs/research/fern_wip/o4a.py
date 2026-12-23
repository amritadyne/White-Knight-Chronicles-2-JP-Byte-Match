import o3z; from o3z import *
OLD=dict(C); OY=dict(o3y.OLD); C.clear()
C['00ca6ac0']=[(l+'N',s.replace('struct M : B { virtual ~M() {} };','struct M0 : B { virtual ~M0() {} };\nstruct M : M0 { virtual ~M() {} };')) for l,s in OY['00ca6ac0'] if l=='u0']
C['00ca69a0']=[(l+'N'+k,s.replace('struct M : B { virtual ~M() {} };','struct M0 : B { virtual ~M0() {} };\nstruct M : M0 { virtual ~M() {} };').replace('fn_00c8f930(tls_00bdd1b0_0.f_0, p, ((B*)p)->size, 27);',b)) for l,s in OY['00ca69a0'] if l=='u0' for k,b in (('a','B* q = (B*)p; fn_00c8f930(tls_00bdd1b0_0.f_0, p, q->size, 27);'),('b','Mem* m = tls_00bdd1b0_0.f_0; fn_00c8f930(m, p, ((B*)p)->size, 27);'),('c','int z = ((B*)p)->size; fn_00c8f930(tls_00bdd1b0_0.f_0, p, z, 27);'))]
C['00e80cb0']=[]
for l,s in OLD['00e80cb0']:
  for k,r in (('i',('struct S { u8 k','enum KE { K0, K1 = 255 };\nstruct S { u8 k')),('u',('switch (s->k)','switch ((u32)s->k)')),('n',('switch (s->k)','switch ((int)s->k)')),('p',('{ if (s->v == a)','{ S* q = s; if (q->v == a)')),('v',('struct S { u8 k','struct S { unsigned char k'))):
    t=s.replace(*r)
    C['00e80cb0'].append((l+k,t))
    C['00e80cb0'].append((l+k+'w',t.replace('{ if (s->v == a) s->v = b; else s->v = 3.40282e+38f;','{ float* q = &s->v; if (*q == a) *q = b; else s->v = 3.40282e+38f;')))
for a in ('00e6cef0','00e6d028'):
  C[a]=[(l+k+m,s.replace('{ virtual ~Ev() {} };','{ int z[%s]; virtual ~Ev() {} };'%k).replace('Ev() {} };\nstruct L','Ev() {} %s };\nstruct L'%m)) for l,s in OLD[a] for k in ('5','6') for m in ('',)]
C['00b88598']=[(k,'#include "wkc2.h"\n'+r+A%('00b88598','00b88598')) for k,r in (
 ('a','struct E { int a, b; u8 u; };\nextern E G[15];\nextern "C" int fn_00b88598(int* o) { E* g = G; for (int i = 0; i < 15; i++) if (!g[i].u) { g[i].a = 0; g[i].b = 0; g[i].u = 1; *o = i; return 0; } return -1; }\n'),
 ('b','struct E { int a, b; u8 u; };\nextern E G[15];\nextern "C" int fn_00b88598(int* o) { int i = 0; while (G[i].u) { i++; if (i == 15) return -1; } G[i].a = 0; G[i].b = 0; G[i].u = 1; *o = i; return 0; }\n'),
 ('c','struct E { int a, b; u8 u; };\nextern E G[15];\nextern "C" int fn_00b88598(int* o) { for (int i = 0; i < 15; i++) { E* e = &G[i]; if (!e->u) { e->a = 0; e->b = 0; e->u = 1; *o = i; return 0; } } return -1; }\n'),
 ('d','struct E { int a, b; u8 u; };\nextern E G[15];\nextern "C" int fn_00b88598(int* o) { for (int i = 0; i < 15; i++) { if (G[i].u) continue; G[i].a = 0; G[i].b = 0; G[i].u = 1; *o = i; return 0; } return -1; }\n'))]
F('00cf19a0','struct E { const char* nm; int y; int k; int w; };\nextern "C" int fn_00c8701c(const char*, const char*);\n','u32 @(Ar<E>* a, const char* s, int k)',*[f'int i = 0; if (k != 0) {{ {l} }} for (; {n} > i; i++) {{ {b} }} return 0;' for n in ('a->n',) for l in ('for (i = 0; i < a->n && (*a)[i].k != k; i++) ;','while (i < a->n) { if ((*a)[i].k == k) break; i++; }','int n = a->n; for (; i < n; i++) if ((*a)[i].k == k) break;','int n = a->n; while (i < n && (*a)[i].k != k) i++;','while (i < a->n && a->d[i].k != k) ++i;') for b in ('E& e = (*a)[i]; if (e.nm && fn_00c8701c(s, e.nm) == 0) return (*a)[i].k;','if ((*a)[i].nm && fn_00c8701c(s, (*a)[i].nm) == 0) return (*a)[i].k;')])
for a in ('00de2530','00de2778'):
  C[a]=[(l,s.replace('extern "C" void* fn_00c8f588(void*, int, int);\n','')) for l,s in OLD[a]]
C['00e03b48']=[(l+k,s.replace('if (!k)',f'{r} if (!k)').replace('t->a',u)) for l,s in OLD['00e03b48'] for k,r,u in (('r','Ar<D*>& A = t->a;','A'),)]
C['00e03b48']+=[('m'+l,s.replace('for (int i','Ar<D*>& A = t->a; for (int i').replace('t->a.n','A.n').replace('t->a[','A[')) for l,s in OLD['00e03b48']]
C['00e03b48']+=[('n'+l,s.replace('for (int i','Ar<D*>& A = t->a; int n = A.n; for (int i').replace('t->a.n','n').replace('t->a[','A[')) for l,s in OLD['00e03b48']]
C['00d36d30']=[(l+k,s.replace('struct Li {','static inline void cp(vf* d, N* p) { %s }\nstruct Li {'%b).replace(c,'cp(h.d, l.h);')) for l,s in OLD['00d36d30'] for c in ('vf* d = h.d; for (N* p = l.h; p; p = p->nx) *d++ = p->v;','N* p = l.h; vf* d = h.d; while (p) { *d++ = p->v; p = p->nx; }') if c in s for k,b in (('a','while (p) { *d++ = p->v; p = p->nx; }'),('b','for (vf* o = d; p; p = p->nx) *o++ = p->v;'),('c','for (int i = 0; p; i++) { d[i] = p->v; p = p->nx; }'),('d','for (int i = 0; p; p = p->nx) d[i++] = p->v;'))]
for a in ('00b13998','00b13ad8'):
  C[a]=[(l,s.replace('int b, c;','u32 b, c;').replace('(void*, int, int, u32)','(void*, u32, u32, u32)')) for l,s in OLD[a]]
if __name__=='__main__':
  for a,it in C.items():
    flags(['-O3'] if a<'00b8b000' else HK)
    if len(sys.argv)>1 and a not in sys.argv[1:]: continue
    try: go(a,it,1,40)
    except Exception as e: print(a,'EXC',str(e)[:200])
