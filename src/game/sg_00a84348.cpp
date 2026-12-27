#include "wkc2.h"
typedef long long s64;
struct Nd_00a84348 { Nd_00a84348* m_0; Nd_00a84348* m_4; int m_8; };
template<class T_00a84348> static inline T_00a84348* nxt(Nd_00a84348* s) { Nd_00a84348* n = s->m_4; if (n->m_8 < 0) return 0; return (T_00a84348*)n; }
static inline void ins(Nd_00a84348* s, Nd_00a84348* n) { s->m_4 = n; s->m_0 = n->m_0; s->m_0->m_4 = s; s->m_4->m_0 = s; }
struct Pt_00a84348 : Nd_00a84348 { int m_12; char z16[148]; int m_164; s64 m_168; char z176[16]; }; struct Gp_00a84348 { char z[36]; Pt_00a84348* m_36; int m_40; char z44[24]; Nd_00a84348 m_68; }; extern Gp_00a84348 g_01534c14_; extern int g_0141b690_[]; extern u32 g_01431570_[]; extern "C" int fn_00aa5d44(u32, const char*, int, const char*, ...);
extern "C" { static Pt_00a84348* __attribute__((noinline)) stub_00a841f8(int, const char*) { Pt_00a84348* r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
s64 f_00a84348(int h) { Pt_00a84348* s = stub_00a841f8(h, "GetPlayCurPos"); if (s) return s->m_164 + s->m_168; return -1; }
// as ._Z10f_00a84348i 00a84348
