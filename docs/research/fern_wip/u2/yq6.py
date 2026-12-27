from alt import *
F='switch (m) { case 0x8007: return 1; case 0x8008: return 2; case 0x800a: return 3; case 0x800b: return 4; } return 0;'
V=[]
for rt in ('u8','int','u32'):
 for ty in ('struct Fl { u8 a, b; };','struct Fl { u16 a : 8; u16 b : 8; };','struct Fl { union { struct { u8 a, b; }; u16 w; }; };'):
  for hd in ('u16* w = &p->m_122; u16 i = *w;','u16 i = p->m_122;'):
   pre='#include "wkc2.h"\n%s\nstruct Rg { char z[12]; u16 a, b; }; struct Ts { char z[122]; u16 m_122; char x[8]; int m_132; }; struct Gx { char z[30]; u16 m_30; }; extern "C" { extern Gx* g_0141c66a_; }\nstatic inline %s fl(int m) { %s }\nstatic inline Rg* rg(Ts* p, int i) { return (Rg*)((char*)p + (int)(16 + i * 4)); }\n'%(ty,rt,F)
   st='*w' if '*w' in hd else 'p->m_122'
   for en in ('*(Fl*)((char*)p + rg(p, i)->b) = r;',):
    V.append(pre+'void f(Ts* p, int s, int d) { Fl r; r.b = fl(d); r.a = fl(s); %s if (i > 15) { int q = p->m_132++; Rg* g = rg(p, q); g->a = 15; g->b = g_0141c66a_->m_30; %s = q; i = q; } %s }\n// as ._Z1fP2Tsii 00b0055c\n'%(hd,st,en))
run('00b0055c',V,1300)
