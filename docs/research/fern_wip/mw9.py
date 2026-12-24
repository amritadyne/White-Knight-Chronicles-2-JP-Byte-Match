import mw8; from mw8 import *
F.clear()
from mam import main
import itertools as it
D9='''extern "C" { u32 fn_00b32610(void*); void fn_00b3990c(void*); }
struct Nd { u32 k, len, x, y; }; struct Bf { u32 h; char* base; int z; volatile u32 cur; u32 cap; u32 last; bool set; inline bool fit(u32 n) const { return n + (cur + 256) < cap; } inline void nw() { NW } 
inline void* get(u32 n) { u32 c = cur; char* b = (char*)base; b += c; last = c; cur = n + c; set = true; return b; } };
extern "C" { Bf* fn_00b3d44c(void*, u32); Nd* fn_00b3258c(Bf*, u32); }
extern void* g __asm__("lbl_G");
struct Pk { u16 t, n; u32 a; u32 b, c; u32 d; };
struct C { Bf* b; u32 h; Nd* n; GG };
'''
P=[]
G=['inline void grow() { n->len = fn_00b32610(b) - (u32)n - 16; fn_00b3990c(g); b = fn_00b3d44c(g, 0); h = b->h; MM b->nw(); }','inline void end() { n->len = fn_00b32610(b) - (u32)n - 16; fn_00b3990c(g); } inline void beg() { b = fn_00b3d44c(g, 0); h = b->h; MM b->nw(); } inline void grow() { end(); beg(); }','inline void grow() { n->len = fn_00b32610(b) - (u32)n - 16; fn_00b3990c(g); set(fn_00b3d44c(g, 0)); } inline void set(Bf* q) { b = q; h = b->h; MM b->nw(); }']
M=['Nd* m = fn_00b3258c(b, 16); m->y = 0; m->k = 1; m->x = 0; m->len = 0; n = m;','n = fn_00b3258c(b, 16); n->k = 1; n->len = 0; n->x = 0; n->y = 0;','Nd* m = new (fn_00b3258c(b, 16)) Nd2; n = m;','Nd* m = (Nd*)fn_00b3258c(b, 16); Nd t = {1, 0, 0, 0}; *m = t; n = m;']
for a in G:
 for m in M:
  for nw in ('set = false; cur = last + 16;','cur = last + 16; set = false;','fin(16);'):
   for f in ('char* f(C* c, u32 n) { if (!c->b->fit(n)) c->grow(); return (char*)c->b->get(n); }','char* f(C* c, u32 n) { Bf* b = c->b; if (!b->fit(n)) { c->grow(); b = c->b; } return (char*)b->get(n); }'):
    d=D9.replace('NW',nw).replace('GG',a.replace('MM',m))
    if 'fin' in nw: d=d.replace('inline void nw()','inline void fin(u32 k) { set = false; cur = last + k; } inline void nw()')
    if 'Nd2' in m: d=d.replace('struct Bf {','struct Nd2 : Nd { inline Nd2() { k = 1; len = 0; x = 0; y = 0; } }; inline void* operator new(__SIZE_TYPE__, void* p) { return p; }\nstruct Bf {',1)
    P.append(SA+d+f)
C('00c62684','P1Cj',*P)
def tc(par,ex,u): 
  return GC+'struct S { int x[5]; u32 a, b, c, d, e, f; }; struct P { int x[5]; Cx* c; }; struct G { int x[2]; u32 i; S* s; P* p; }; extern G g __asm__("lbl_G");\nstatic inline void tc(Cx* k, %s i, %s) { if (k->c + 2 > k->e) { if (k->cb(k, 2) != 0) return; } u32* q = k->c; q[0] = (1 << 18) | (0x1a08 + i * 32); q[1] = %s; k->c += 2; }\nvoid f() { u32 i = g.i; S* s = g.s; tc(g.p->c, i, %s); }'%(u,', '.join('u32 '+x for x in par),ex,', '.join('s->'+x for x in par))
xs=[e for e in list(Ex())[4:5]]
import random; random.seed(1)
pp=list(it.permutations('abcdef')); random.shuffle(pp)
C('00b826fc','v',*[tc(p,xs[0],u) for p in pp[:90]+[tuple('fabcde'),tuple('eabcdf'),tuple('bcdeaf'),tuple('bcdafe')] for u in ('u8',)])
if __name__=='__main__': main()
