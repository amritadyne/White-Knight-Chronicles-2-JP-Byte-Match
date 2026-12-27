import itertools,re,os; S=os.environ['S']; import fl
W='#include "wkc2.h"\n'
V=[]
K={'u':('union Ky { struct { u16 i; u16 g; }; u32 w; };','Ky k'),'s':('struct Ky { u16 i; u16 g; };','Ky k'),'b':('struct Ky { u32 i : 16; u32 g : 16; };','Ky k'),'w':('struct Ky { u32 w; };','Ky k'),'n':('typedef u32 Ky;','Ky k'),'c':('struct Ky { u16 i; u16 g; Ky(u32 w) : i(w >> 16), g(w) {} };','u32 kk')}
for kk,(kd,q) in K.items():
 I={'w':'(k.w >> 16)','n':'(k >> 16)'}.get(kk,'k.i'); G={'w':'(u16)k.w','n':'(u16)k'}.get(kk,'k.g')
 pre='Ky k(kk); ' if kk=='c' else ''
 for t in ('Nd* r = 0; u16 i = I; if (i <= 127) r = &p->e[i];','Nd* r = 0; u32 i = I; if (i <= 127) r = &p->e[i];','Nd* r = p->at2(I);','Nd* r = p->at(k);','Nd* r = 0; if (I <= 127) r = &p->e[I];','Nd* r = p->at3(I);'):
  for c in ('if (r->g != G) TR','u16 g = G; if (r->g != g) TR','u32 g = G; if (r->g != g) TR'):
   for o in ('Pl* p = *pp; T','u16 g0 = G; Pl* p = *pp; T'):
    V.append(W+'#define TR __asm__ volatile ("tw 31,1,1");\nextern "C" void fn_00b2ac1c(void*, u32);\n'+kd+'\nstruct Xx { u32 a[192]; void ps(u32 k) { fn_00b2ac1c(this, k); } }; struct Nd { u8 z; u8 fl; u16 g; u32 y[5]; u32 id; u32 w[3]; }; struct Pl { u32 a, b; Xx x; Nd e[128]; Nd* at2(u16 i) { Nd* r = 0; if (i <= 127) r = &e[i]; return r; } Nd* at3(u32 i) { Nd* r = 0; if (i <= 127) r = &e[i]; return r; } Nd* at(Ky k) { Nd* r = 0; if (I <= 127) r = &e[I]; return r; } }; struct Hh { Pl* p; };\nvoid f(Pl** pp, QQ) { '.replace('QQ',q).replace('I',I)+pre+(o.replace('T',t)+' '+c).replace('G',G).replace('I',I)+' if (!r->fl) { fn_00b2ac1c((char*)p + 8, r->id); r->fl = 1; } }\n// as ._Z1fPP2Pl2Ky 00b26b44\n')
fl.fl('00b26b44',V)
