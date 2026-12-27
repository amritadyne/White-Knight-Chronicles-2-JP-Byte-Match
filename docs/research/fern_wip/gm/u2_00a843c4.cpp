#include "wkc2.h"
typedef long long s64;
struct Nd { Nd* m_0; Nd* m_4; int m_8; };
template<class T> static inline T* nxt(Nd* s) { Nd* n = s->m_4; if (n->m_8 < 0) return 0; return (T*)n; }
static inline void ins(Nd* s, Nd* n) { s->m_4 = n; s->m_0 = n->m_0; s->m_0->m_4 = s; s->m_4->m_0 = s; }
struct Pt : Nd { int m_12; char z16[148]; int m_164; s64 m_168; char z176[16]; }; struct Gp { char z[36]; Pt* m_36; int m_40; char z44[24]; Nd m_68; }; extern Gp g_01534c14_; extern int g_0141b690_[]; extern u32 g_01431570_[]; extern "C" int fn_00aa5d44(u32, const char*, int, const char*, ...);
struct Cm { int m_0, m_4, m_8, m_12; int z[12]; }; typedef void (*Fn)(Pt*, Cm*); extern const Fn VT0135482c_[]; extern const Fn VT01354888_[];
static Pt* __attribute__((noinline)) stub_00a841f8(int, const char*) { Pt* r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static Pt* __attribute__((noinline)) stub_00a982fc(int, const char*) { Pt* r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
void f(int h, Cm* q) { int c = q->m_0; Pt* s = stub_00a841f8(h, "Command"); if (s && (unsigned)c <= 21) VT0135482c_[c](s, q); }
// as ._Z1fiP2Cm 00a843c4
