#include "wkc2.h"
struct Sv { u32 t, v; }; struct E32 { u32 k0, k4, k8, k12; char* k16; int k20; char* k24; char p[2]; u8 b30; bool b31; }; struct TT { char p[20]; E32** k20; u32* k24; u32* k28; }; struct GG4 { TT* k0; char p[2]; bool b6; }; extern GG4 g_014fadec; extern char g_011aff30[];
extern "C" int fn_00041b4c(Sv*);
extern "C" const char* fn_00041bd0(Sv*);
extern "C" u32 fn_000769b4(void*, const char*, int, int, int, int);
extern "C" char* fn_0003f3ec(const char*, const char*);

static inline bool okk() { TT* t = g_014fadec.k0; if (!t->k20 || !t->k24 || !t->k28) return false; int i = g_014fadec.b6; if (!t->k20[i] || !t->k24[i]) return false; return t->k28[i] < t->k24[i]; }
static inline u32 hx(const char* s) { return fn_000769b4(g_011aff30, s, 0, -1, 0, 0); }
static inline u32 hs(Sv*& a) { if (a->t == 0) return hx(fn_00041bd0(a++)); return fn_00041b4c(a++); }
static inline void inc() { g_014fadec.k0->k28[g_014fadec.b6]++; }
static inline int inl(Sv* a, int n) { if (!okk()) return 0; u32 h0 = hs(a); u32 h1 = hs(a); int c = fn_00041b4c(a++); u32 h2 = hs(a); const char* s = fn_00041bd0(a++); int e = fn_00041b4c(a++); int f = fn_00041b4c(a++); const char* s2 = fn_00041bd0(a++); u32 z = 0; if (n > 8) z = fn_00041b4c(a);  TT* t = g_014fadec.k0; int i = g_014fadec.b6; E32* p = &t->k20[i][t->k28[i]]; p->k0 = h0; p->k4 = h1; p->b30 = c; p->k8 = h2; p->k12 = z; p->k16 = fn_0003f3ec(s, s); p->b31 = e != 0; p->k20 = f; p->k24 = fn_0003f3ec(s2, s2); g_014fadec.k0->k28[g_014fadec.b6]++;     return 1; }
extern "C" int fn_004b05f4(Sv* a, int n) { return inl(a, n) != 0; }
