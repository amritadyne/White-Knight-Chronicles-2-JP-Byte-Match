#include "wkc2.h"
typedef long long s64;
struct Nd { Nd* m_0; Nd* m_4; int m_8; };
template<class T> static inline T* nxt(Nd* s) { Nd* n = s->m_4; if (n->m_8 < 0) return 0; return (T*)n; }
static inline void ins(Nd* s, Nd* n) { s->m_4 = n; s->m_0 = n->m_0; s->m_0->m_4 = s; s->m_4->m_0 = s; }
struct Pt : Nd { int m_12; char z16[148]; int m_164; s64 m_168; char z176[16]; }; struct Gp { char z[36]; Pt* m_36; int m_40; char z44[24]; Nd m_68; }; extern Gp g_01534c14_; extern int g_0141b690_[]; extern u32 g_01431570_[]; extern "C" int fn_00aa5d44(u32, const char*, int, const char*, ...);
Pt* f(int id, const char* n) { if (id >= 0 && id <= g_01534c14_.m_40 - 1) { Pt* s = &g_01534c14_.m_36[id]; if (s->m_12 & 1) return s; } if (n && (g_0141b690_[0] & 2)) fn_00aa5d44(g_01431570_[0], "d:/prj/sgx/newsgsys/source/sgx/sgxport.c", 380, "sgxPort%s unknown ID (%d)\n", n, id); return 0; }
// as ._Z1fiPKc 00a841f8
