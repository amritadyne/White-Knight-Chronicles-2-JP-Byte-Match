import mw9; from mw9 import *
F.clear()
from mam import main
import itertools as it
D9='''extern "C" { u32 fn_00b32610(void*); void fn_00b3990c(void*); }
struct Nd { u32 k, len, x, y; inline Nd() CT }; inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
struct Bf { u32 h; char* base; int z; VV u32 cur; u32 cap; WW u32 last; bool set; inline bool fit(u32 n) const { return n + (cur + 256) < cap; } inline void nw() { set = false; cur = last + 16; } 
inline void* get(u32 n) { AL } };
extern "C" { Bf* fn_00b3d44c(void*, u32); void* fn_00b3258c(Bf*, u32); }
extern void* g __asm__("lbl_G");
struct Pk { u16 t, n; u32 a; u32 b, c; u32 d; };
struct C { Bf* b; u32 h; Nd* n; inline void grow() { Nd* o = n; o->len = fn_00b32610(b) - (u32)n - 16; fn_00b3990c(g); b = fn_00b3d44c(g, 0); h = b->h; n = new (fn_00b3258c(b, 16)) Nd; b->nw(); } };
'''
CT=['{ k = 1; len = 0; x = 0; y = 0; }','{ y = 0; x = 0; len = 0; k = 1; }',': k(1), len(0), x(0), y(0) {}','{ len = 0; x = 0; k = 1; y = 0; }']
AL=['u32 c = cur; char* b = (char*)base; b += c; last = c; cur = n + c; set = true; return b;','u32 c = cur; char* p = base + c; last = c; cur = c + n; set = true; return p;','set = true; u32 c = cur; char* p = base + c; last = c; cur = c + n; return p;','last = cur; set = true; cur += n; return base + last;']
P=[]
for v,w in (('',''),('volatile',''),('volatile','volatile')):
 for ct in CT:
  for al in AL:
   for f in ('char* f(C* c, u32 n) { if (!c->b->fit(n)) c->grow(); return (char*)c->b->get(n); }',):
    P.append(SA+D9.replace('VV',v).replace('WW',w).replace('CT',ct).replace('AL',al)+f)
C('00c62684','P1Cj',*P)
if __name__=='__main__': main()
