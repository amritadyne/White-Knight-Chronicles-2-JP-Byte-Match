import mp2
from mab import *
from mp2 import SC,TRAP
O={k:list(v) for k,v in F.items()}; F.clear()
from mam import main
ST='extern "C" { static __attribute__((noinline)) void fn_00b3970c(void* a, void* b, int c) { __asm__ volatile ("" : : "r"(a), "r"(b), "r"(c) : "memory"); stub_any(); } }\n'
for a in ('00b3b0cc','00b3b1ec','00b3b728'):
 F[a]=[(k,s.replace('extern "C" int fn_00b3970c(void*, void*, int);',ST)) for k,s in O[a]]
 F[a]+=[(k+'c',s.replace('fn_00b3970c((char*)t + 96, m, 112)','t->c.g(m, 112)').replace('struct T { int x[10]; Sp sp;','struct Cc { int x; void g(void* m, int n) { fn_00b3970c(this, m, n); } }; struct T { int x[10]; Sp sp; Cc c;')) for k,s in F[a]]
P=[]
for v in ('void put(V n) { m.lock(); ((N*)n)->nx = hd; hd = (N*)n; m.unlock(); s.post(); }','void put(N* n) { m.lock(); N* h = hd; n->nx = h; hd = n; m.unlock(); s.post(); }','void put(N* n) { m.lock(); add(n); m.unlock(); s.post(); } void add(N* n) { n->nx = hd; hd = n; }'):
 for ty in ('void*','u32'):
  for k,s in O['00b38e08']: P.append(s.replace('void put(N* n) { m.lock(); n->nx = hd; hd = n; m.unlock(); s.post(); }',v.replace('V',ty)).replace('f(Lp* p, N* n)','f(Lp* p, %s n)'%(ty if 'V' in v else 'N*')))
C('00b38e08','P2LpPv',*[p for p in P if 'Lp* p, void*' in p])
F['00b38e08']+=[]
C('00b38e08x','P2Lpj') if 0 else None
G2=['s.wait(); if (!hd) { TT } m.lock(); N* r = hd; hd = r->nx; m.unlock(); return r;','s.wait(); if (hd == 0) { TT } m.lock(); N* r = hd; N* q = r->nx; hd = q; m.unlock(); return r;','s.wait(); N* r = hd; if (!r) { TT } m.lock(); r = hd; hd = r->nx; m.unlock(); return r;']
def lists(a):
 out=[]
 for k,s in O[a]:
  i=s.index('N* get() {'); j=s.index('void put(N*'); 
  for z,g in enumerate(G2): out.append((k+'g%d'%z,s[:i]+'N* get() { '+g.replace('TT',TRAP)+' } '+s[j:]))
  out.append((k+'pr',s[:i]+'N* pop() { N* r = hd; hd = r->nx; return r; } N* get() { s.wait(); if (!hd) { %s } m.lock(); N* r = pop(); m.unlock(); return r; } '%TRAP+s[j:]))
 return out
F['00b38f14']=lists('00b38f14')
def refs(l,m):
 r=[]
 for k,s in l:
  r.append((k,s)); r.append((k+'R',s.replace('N* n = t->%s.get(); *o = t->%s.v;'%(m,m),'Lp& l = t->%s; N* n = l.get(); *o = l.v;'%m).replace('t->a.v','l.v')))
  r.append((k+'G',s.replace('N* get() {','N* get2(u32* o) { N* n = get(); *o = v; return n; } N* get() {').replace('N* n = t->%s.get(); *o = t->%s.v;'%(m,m),'N* n = t->%s.get2(o);'%m).replace('t->a.v','*o')))
 return r
F['00b3b488']=refs(lists('00b3b488'),'b')[::1]; F['00b3b5b8']=refs(O['00b3b5b8'],'a')
W=[]
for k,s in O['00b3903c']:
 for i,b in enumerate(('u32 v = (1 << t->n) - 1; t->m.lock(); if ((t->mask & v) != v) { Cv* c = &t->c; do c->wt(); while ((t->mask & v) != v); } t->m.unlock();','u32 v = (1 << t->n) - 1; t->m.lock(); Cv& c = t->c; while ((t->mask & v) != v) c.wt(); t->m.unlock();','u32 v = (1 << t->n) - 1; Mx& m = t->m; m.lock(); while (v != (t->mask & v)) t->c.wt(); m.unlock();')):
  j=s.index('void f('); W.append((k+str(i),s[:j]+'void f(W* t) { %s }'%b))
F['00b3903c']=W
if __name__=='__main__': main()
