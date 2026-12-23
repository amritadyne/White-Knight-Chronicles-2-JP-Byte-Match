from mab import *; F.clear()
from mam import main
import itertools as it
X='extern "C" void* fn_00bc8580(void*, const void*, u32) throw();\nstruct O; struct H; extern "C" void* fn_00c62684(H*, u32); extern "C" void* fn_00b32654(O*, u32); extern "C" u32 fn_00b63210(void*, void*); extern "C" int fn_00b63268(void*, u32, int*);\nstruct O { int x[3]; int cur; int y; int beg; bool b; void* al(u32 n) { return fn_00b32654(this, n); } void end(u32 n) { %s } }; struct H { O* o; void* get(u32 n) { return fn_00c62684(this, n); } void end(u32 n) { o->end(n); } };\n'
EN=('cur = beg + n; b = false;','b = false; cur = beg + n;')
P=[]
for e in EN:
 for ci in (0,1):
  for body in ('Pk* p = (Pk*)h->get(16); void* d = h->o->al(m); fn_00bc8580(d, s, m); I h->end(16);','Pk* p = (Pk*)h->get(16); I h->end(16);'):
   for ini in ('p->a = 20; p->b = 0; p->c = 0; p->d = (n * 4) & ~15; p->e = id; p->p = D;','p->p = D; p->d = (n * 4) & ~15; p->e = id; p->c = 0; p->b = 0; p->a = 20;','p->a = 20; p->b = 0; p->e = id; p->p = D; p->d = (n * 4) & ~15; p->c = 0;'):
    pre='struct Pk { short a, b, c, d; int e; void* p; };\nstatic inline void* cp(H* h, const void* s, u32 m) { void* d = h->o->al(m); fn_00bc8580(d, s, m); return d; }\n'
    if 'fn_' in body: b='u32 m = n * 4; '+body.replace('I',ini.replace('D','d'))
    else: b=body.replace('I',ini.replace('D','cp(h, s, n * 4)'))
    if ci: src=pre+'static inline void g(H* h, int id, void* s, int n) { %s }\nvoid f(H* h, int id, void* s, int n) { g(h, id, s, n); }'%b
    else: src=pre+'void f(H* h, int id, void* s, int n) { %s }'%b
    P.append(X%e+src)
C('00b02fd8','P1HiPvi',*P)
R=[]
for e in EN:
  for ini in ('p->a = 13; p->b = 16; p->c = 32; p->d = 0; p->e = r; p->g = n + z; p->h = id;','p->e = r; p->c = 32; p->g = n + z; p->d = 0; p->h = id; p->a = 13; p->b = 16;','p->e = r; p->g = n + z; p->c = 32; p->d = 0; p->h = id; p->a = 13; p->b = 16;'):
   for w in ('Pk* p = (Pk*)h->get(32); int z; u32 k2 = fn_00b63210(s, k); int r = fn_00b63268(s, k2, &z); I h->end(32);','Pk* p = (Pk*)h->get(32); int z, r; r = fn_00b63268(s, fn_00b63210(s, k), &z); z += n; I h->end(32);'):
     i2=ini.replace('n + z','z') if 'z += n' in w else ini
     R.append(X%e+'struct Pk { short a, b, c, d; int e; int g; int h; };\nvoid f(H* h, int id, void* s, int n, void* k) { %s }'%w.replace('I',i2))
C('00b02a2c','P1HiPviS1_',*R)
F['00b02fd8']+=[(k+'q',s.replace('00b02a2c','00b02fd8')) for k,s in []]
if __name__=='__main__': main()
