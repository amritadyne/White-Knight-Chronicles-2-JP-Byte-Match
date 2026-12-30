#include "wkc2.h"
struct En { u16 a, b; }; struct Vt { virtual void a0(); virtual void a1(); virtual void a2(); virtual void a3(); virtual void a4(); virtual void a5(); virtual void rl(u16 k, void* w); };
struct Ls { En e[8]; u8 y; u8 n; }; struct Hd { u8 z[2]; u8 m_2; };
extern "C" void* xg(Hd* q, Ls* l, Vt* v, void* w);
void* xg(Hd* q, Ls* l, Vt* v, void* w) { u32 h = (u32)l; for (int i = 0; i < ((Ls*)h)->n; i++) { if (((Ls*)h)->e[i].b != 0xffff) v->rl(((Ls*)h)->e[i].b, w); } ((Ls*)h)->n = 0; q->m_2 = 0; return (char*)l + 64; }
// as .xg 01013e88
