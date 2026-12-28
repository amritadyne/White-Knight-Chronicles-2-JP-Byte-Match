#include "wkc2.h"
struct En_010143c8_010143c8 { u16 a, b; u16 gi() const { return b; } }; 
struct Vt_010143c8_010143c8 { virtual void a0(); virtual void a1(); virtual void a2(); virtual void a3(); virtual void a4(); virtual void a5(); virtual void rl(u16 k, void* w); };
struct Ls_010143c8_010143c8 { En_010143c8_010143c8 e[8]; u8 y; u8 n; }; struct Hd_010143c8_010143c8 { u8 z[2]; u8 m_2; };
void f_010143c8(Hd_010143c8_010143c8* h, Ls_010143c8_010143c8* l, Vt_010143c8_010143c8* v, void* w) { u32 h9_ = (u32)l; for (int i = 0; i < ((Ls_010143c8_010143c8*)h9_)->n; i++) { if (((Ls_010143c8_010143c8*)h9_)->e[i].b != 0xffff) v->rl(((Ls_010143c8_010143c8*)h9_)->e[i].b, w); } ((Ls_010143c8_010143c8*)h9_)->n = 0; h->m_2 = 0; }
// as ._Z10f_010143c8P20Hd_010143c8_010143c8P20Ls_010143c8_010143c8P20Vt_010143c8_010143c8Pv 010143c8
