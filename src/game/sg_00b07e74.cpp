#include "wkc2.h"
typedef u32 __attribute__((may_alias)) ua; // read and written through a union in_00b07e74 the original
struct Al_00b07e74 { u32 z[4]; }; struct Hd_00b07e74 { u32 m_0; u32 m_4; int m_8; u32 m_12; void st(int a, u32 b, ua c, u32 d) { m_0 = a; m_4 = b; m_8 = c; m_12 = d; } };
struct Rg_00b07e74 { int m_0; const char* m_4; u32 m_8, m_12, m_16, m_20, m_24; Hd_00b07e74* m_28; Al_00b07e74 m_32; };
struct Tt_00b07e74 { char z[108]; Rg_00b07e74* m_108; };
extern "C" { void fn_00b33864(Al_00b07e74*, u8); u32 fn_00b34268(Al_00b07e74*, u32*, u32*); void fn_0105ab88(void*); extern char* g_01550424;  }
struct Gg_00b07e74 { int z[4]; int m[2]; void w() { fn_0105ab88((void*)m); } }; static Gg_00b07e74 lbl_01550424;
static inline void wk(Gg_00b07e74* g) { fn_0105ab88((void*)&g->m); }
static inline void wr(Gg_00b07e74& g) { fn_0105ab88((void*)&g.m); }
static inline Hd_00b07e74* at(u32 a, u32 b) { return (Hd_00b07e74*)(a + b); }
static inline Hd_00b07e74* ap(char* a, u32 b) { return (Hd_00b07e74*)(a + b); }
static inline Hd_00b07e74* aq(Rg_00b07e74* r) { u32 o = r->m_16; return (Hd_00b07e74*)(o + (u32)r->m_4); }
static inline void cl(Rg_00b07e74* r) { Hd_00b07e74* q = r->m_28; if (q) { int s = r->m_0; q->st(s, (r->m_16 - r->m_24 - 16) >> 4, s != 3, 0); } }
void f_00b07e74(Tt_00b07e74* t) { Rg_00b07e74* r = t->m_108; cl(r); if (r->m_20 - r->m_16 < 128) { if (r->m_4) { if (r->m_28) r->m_28->m_12 = 1; fn_00b33864(&r->m_32, 0); } r->m_4 = (const char*)fn_00b34268(&r->m_32, &r->m_12, &r->m_8); r->m_20 = r->m_12; r->m_16 = 0; r->m_24 = 0; r->m_28 = 0; } r->m_24 = r->m_16; r->m_28 = (Hd_00b07e74*)(r->m_24 + (u32)r->m_4); r->m_0 = 3; r->m_28->m_0 = 3; r->m_28->m_4 = 0; r->m_28->m_8 = 0; r->m_16 += 16; if (r->m_28) r->m_28->m_12 = 1; fn_00b33864(&r->m_32, 1); wr(lbl_01550424); }
// as ._Z10f_00b07e74P11Tt_00b07e74 00b07e74
