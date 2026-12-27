import itertools,re,os; S=os.environ['S']; import fl
W='#include "wkc2.h"\n'
V=[]
H=W+'struct Aa { int z; u32 cur, end; u32 al(u32 n) { u32 p = cur; u32 q = p + n; if (q > end) { __asm__ volatile ("tw 31,1,1"); return 0; } cur = q; return p; } };\n%s u32 g(Aa* a, u32 n, u32 al) { u32 m = a->cur %% al; if (m) a->al(al - m); return a->al(n); }\nstatic inline u32 up(u32 n, u32 a) { return (n + a - 1) & ~(a - 1); }\n'
for q in ('static inline',):
 for rt,rc in (('void*','(void*)'),('u32','')):
  for e in ('(n + 15) & ~15','(n + 15) & 0xfffffff0','up(n, 16)','(n + 15) / 16 * 16'):
   for al in ('16',):
    for sg in ('Aa* a','volatile Aa* a_c','void* a_c'):
     for pre in ('','u32 k = E; '):
      V.append(H%q+'%s f(%s, u32 n) { %s%sreturn %sg(a, %s, %s); }\n// as ._Z1fP2Aaj 00b2f1e4\n'%(rt,sg,'Aa* a = (Aa*)a_c; ' if '_c' in sg else '',pre.replace('E',e),rc,'k' if pre else e,al))
fl.fl('00b2f1e4',V)
V=[]
for t in ('Nd* r = 0; u16 i = k.i; if (i <= 127) r = &p->e[i];','Nd* r = p->at(k);','Nd* r = p->at2(k.i);','Nd* r = 0; if (k.i <= 127) r = &p->e[k.i];'):
 for q in ('Ky k','u32 kk','const Ky& k','Ky* kp'):
  for c in ('if (r->g != k.g) TR','if (k.g != r->g) TR'):
   for e in ('if (!r->fl) { fn_00b2ac1c((char*)p + 8, r->id); r->fl = 1; }','if (!r->fl) { p->x.ps(r->id); r->fl = 1; }'):
    for ps in ('Pl* p = *pp;','Pl* p = h->p;'):
     pre='' if 'kk' not in q and 'kp' not in q else 'Ky k; k.w = kk; ' if 'kk' in q else 'Ky k = *kp; '
     V.append(W+'#define TR __asm__ volatile ("tw 31,1,1");\nextern "C" void fn_00b2ac1c(void*, u32);\nunion Ky { struct { u16 i; u16 g; }; u32 w; };\nstruct Xx { u32 a[192]; void ps(u32 k) { fn_00b2ac1c(this, k); } }; struct Nd { u8 z; u8 fl; u16 g; u32 y[5]; u32 id; u32 w[3]; }; struct Pl { u32 a, b; Xx x; Nd e[128]; Nd* at2(u16 i) { Nd* r = 0; if (i <= 127) r = &e[i]; return r; } Nd* at(Ky k) { Nd* r = 0; if (k.i <= 127) r = &e[k.i]; return r; } }; struct Hh { Pl* p; };\nvoid f(%s, %s) { %s%s %s %s %s }\n// as ._Z1fPP2Plj 00b26b44\n'%('Pl** pp' if '*pp' in ps else 'Hh* h',q,pre,ps,t,c,e))
fl.fl('00b26b44',V)
