import mp3
from mab import *
O={k:list(v) for k,v in F.items()}; F.clear()
from mp2 import H,TRAP
from mam import main
h=H(0,0,1)
ST='extern "C" { static __attribute__((noinline)) void fn_00b3970c(void* a, void* b, int c) { __asm__ volatile ("" : : "r"(a), "r"(b), "r"(c) : "memory"); stub_any(); } }\nstruct Q { int x; void put(void* m, int n) { fn_00b3970c(this, m, n); } };\nstruct T { int x[10]; Sp sp; Q q; };\n'
for a,x,y in (('00b3b0cc',0,1),('00b3b1ec',1,0)):
 P=[]
 for i,t in enumerate(('M* m = (M*)t->sp.get(); SS fn_00b3970c(&t->q, m, 112);','Q* q = &t->q; M* m = (M*)t->sp.get(); SS q->put(m, 112);','M* m = (M*)t->sp.get(); Q& q = t->q; SS q.put(m, 112);','M* m = (M*)t->sp.get(); SS int n = 112; t->q.put(m, n);','M* m = (M*)t->sp.get(); Q* q = &t->q; SS fn_00b3970c(q, m, 112);')):
  for ss in ('m->a = %d; m->b = %d;'%(x,y),'m->b = %d; m->a = %d;'%(y,x)):
   for ty in ('u8 a, b;','bool a, b;','volatile u8 a, b;'):
    P.append(h.replace('u8 a, b;',ty)+ST+'void f(T* t) { %s }'%t.replace('SS',ss))
 for ty in ('u8 a, b;','bool a, b;'):
  P.append(h.replace('u8 a, b;','bool a, b; void ini(bool p, bool q) { a = p; b = q; }')+ST+'void f(T* t) { M* m = (M*)t->sp.get(); m->ini(%d, %d); t->q.put(m, 112); }'%(x,y))
  P.append(h+ST+'static inline void go(T* t, u8 p, u8 q) { M* m = (M*)t->sp.get(); m->a = p; m->b = q; t->q.put(m, 112); }\nvoid f(T* t) { go(t, %d, %d); }'%(x,y))
  P.append(h+ST+'static inline void go(T* t, u8 p, u8 q) { M* m = (M*)t->sp.get(); m->b = q; m->a = p; t->q.put(m, 112); }\nvoid f(T* t) { go(t, %d, %d); }'%(x,y))
 C(a,'P1T',*P)
P=[]
W='struct W { char x[348]; int n; char y[4216]; Mx m; Cv c; u32 mask; WW };\n'
for l in (0,1):
 for b in ('u32 v = (1 << t->n) - 1; t->m.lock(); if ((t->mask & v) != v) { Cv* c = &t->c; do c->wt(); while ((t->mask & v) != v); } t->m.unlock();','u32 v = (1 << t->n) - 1; t->m.lock(); Cv& c = t->c; while ((t->mask & v) != v) c.wt(); t->m.unlock();','u32 v = (1 << t->n) - 1; Mx& m = t->m; m.lock(); while (v != (t->mask & v)) t->c.wt(); m.unlock();','u32 v = (1 << t->n) - 1; t->m.lock(); t->w(v); t->m.unlock();','u32 v = (1 << t->n) - 1; Mx& m = t->m; m.lock(); t->w(v); m.unlock();','t->g();'):
  for wt in ('if (!b) { %s } fn_0105afa8(c, 0);'%TRAP,):
   P.append(H(l,0,0)+W.replace('WW','void w(u32 v) { while ((mask & v) != v) c.wt(); } void g() { u32 v = (1 << n) - 1; m.lock(); while ((mask & v) != v) c.wt(); m.unlock(); }')+'void f(W* t) { %s }'%b)
C('00b3903c','P1W',*P)
if __name__=='__main__': main()
