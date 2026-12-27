#include "wkc2.h"
extern int g_0141b690_[]; extern u32 g_0143156c_[]; extern u32 g_01431570_[]; extern "C" int fn_00aa5d44(u32, const char*, int, const char*, ...);
static inline u32 le(u32 x) { return (x << 24) | ((x << 8) & 0xff0000) | ((x >> 8) & 0xff00) | (x >> 24); }
struct Wv { char z[56]; }; struct Rh { u32 a; int m_4; Wv w[1]; }; struct Rr { char z[36]; char* m_36; int y[2]; int m_48; char x[88]; int m_140; }; struct Gw { char z[16]; u32 m_16; }; extern Gw g_0141b654_;
static Rr* __attribute__((noinline)) stub_00a93b0c(int, const char*) { Rr* r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
Wv* f(int id, int k, int** o) { Rr* s = stub_00a93b0c(id, "FindWave"); if (!s) return 0; if (o) *o = &s->m_140; if ((u32)(k + 1000) <= 64) { g_0141b654_.m_16 = le(k + 1000); return (Wv*)&g_0141b654_; } if (s->m_36 && k >= 0 && k <= s->m_48 - 1) return (Wv*)(s->m_36 + 8) + k; return 0; }
// as ._Z1fiiPPi 00a95398
