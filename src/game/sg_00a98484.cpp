#include "wkc2.h"
typedef long long s64;
struct Nd_00a98484 { Nd_00a98484* m_0; Nd_00a98484* m_4; int m_8; };
template<class T_00a98484> static inline T_00a98484* nxt(Nd_00a98484* s) { Nd_00a98484* n = s->m_4; if (n->m_8 < 0) return 0; return (T_00a98484*)n; }
static inline void ins(Nd_00a98484* s, Nd_00a98484* n) { s->m_4 = n; s->m_0 = n->m_0; s->m_0->m_4 = s; s->m_4->m_0 = s; }
struct Pt_00a98484 : Nd_00a98484 { int m_12; char z16[148]; int m_164; s64 m_168; char z176[16]; }; struct Gp_00a98484 { char z[36]; Pt_00a98484* m_36; int m_40; char z44[24]; Nd_00a98484 m_68; }; extern Gp_00a98484 g_01534c14_; extern int g_0141b690_[]; extern u32 g_01431570_[]; extern "C" int fn_00aa5d44(u32, const char*, int, const char*, ...);
struct Cm_00a98484 { int m_0, m_4, m_8, m_12; int z[12]; }; typedef void (*Fn)(Pt_00a98484*, Cm_00a98484*); extern const Fn VT0135482c_[]; extern const Fn VT01354888_[];
extern "C" { static Pt_00a98484* __attribute__((noinline)) stub_00a841f8(int, const char*) { Pt_00a98484* r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
extern "C" { static Pt_00a98484* __attribute__((noinline)) stub_00a982fc(int, const char*) { Pt_00a98484* r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
void f_00a98484(int h, Cm_00a98484* q) { int c = q->m_0; Pt_00a98484* s = stub_00a982fc(h, "Command"); if (s && (unsigned)c <= 21) VT01354888_[c](s, q); }
// as ._Z10f_00a98484iP11Cm_00a98484 00a98484
