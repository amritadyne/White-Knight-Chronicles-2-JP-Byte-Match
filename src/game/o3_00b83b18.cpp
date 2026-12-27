extern "C" void stub_any();
#include "wkc2.h"
extern "C" void stub_any();
struct Ct_00b83b18 { u32* beg; u32* end; u32* cur; int (*cb)(Ct_00b83b18*, u32); };
static inline void w1(Ct_00b83b18* c, u32 a, u32 b) { if (c->cur + 2 > c->end) { if (c->cb(c, 2) != 0) return; } u32* q = c->cur; q[0] = a; q[1] = b; c->cur += 2; }
static inline void sci(Ct_00b83b18* c, u16 x, u16 y, u16 w, u16 h) { if (c->cur + 3 > c->end) { if (c->cb(c, 3) != 0) return; } u32* q = c->cur; q[0] = 0x808c0; q[1] = x | (w << 16); q[2] = y | (h << 16); c->cur += 3; }
union U_00b83b18 { float f; u32 u; };
static inline u32 fu(float f) { U_00b83b18 u; u.f = f; return u.u; }
struct P3_00b83b18 { u32 z[5]; Ct_00b83b18* c; }; struct G_00b83b18 { u32 z[23]; P3_00b83b18* a; }; extern G_00b83b18* g __asm__("lbl_g");
struct V_00b83b18 { u16 x, y, w, h; float mn, mx; float sc[4]; float of[4]; u16 sx, sy, sw, sh; u32 w56, w60; u32 d64, d68, d72, d76; };
static inline void vp(Ct_00b83b18* c, u16 x, u16 y, u16 w, u16 h, float mn, float mx, const float* sc, const float* of) { if (c->cur + 24 > c->end) { if (c->cb(c, 24) != 0) return; } U_00b83b18 o[4], s[4]; o[0].f = of[0]; o[1].f = of[1]; o[2].f = of[2]; o[3].f = of[3]; s[0].f = sc[0]; s[1].f = sc[1]; s[2].f = sc[2]; s[3].f = sc[3]; u32 a = fu(mn), b = fu(mx);  u32* q = c->cur; q[0] = 0x80a00; q[1] = x | (w << 16); q[2] = y | (h << 16); c->cur += 3;  q = c->cur; q[0] = 0x80394; q[1] = a; q[2] = b; c->cur += 3; q = c->cur; q[0] = 0x200a20; q[1] = o[0].u; q[2] = o[1].u; q[3] = o[2].u; q[4] = o[3].u; q[5] = s[0].u; q[6] = s[1].u; q[7] = s[2].u; q[8] = s[3].u; c->cur += 9; q = c->cur; q[0] = 0x200a20; q[1] = o[0].u; q[2] = o[1].u; q[3] = o[2].u; q[4] = o[3].u; q[5] = s[0].u; q[6] = s[1].u; q[7] = s[2].u; q[8] = s[3].u; c->cur += 9;  }
void f_00b83b18(V_00b83b18* v) { G_00b83b18* p = g; vp(p->a->c, v->x, v->y, v->w, v->h, v->mn, v->mx, v->sc, v->of); sci(p->a->c, v->sx, v->sy, v->sw, v->sh); w1(p->a->c, 0x41d90, v->w56); w1(p->a->c, 0x41d8c, v->w60); }
// as ._Z10f_00b83b18P10V_00b83b18 00b83b18
