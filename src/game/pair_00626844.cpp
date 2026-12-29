#include "wkc2.h"
struct Y; struct N { char p[404]; Y* k404; };
extern u32 g_011aff30;
extern "C" u32 fn_000769b4(u32*, const char*, int, int, int, int);
static inline u32 hs(const char* s) { return fn_000769b4(&g_011aff30, s, 0, -1, 0, 0); }
struct T { const char* k0; }; struct M; struct S { char p[36]; char* k36; }; struct F;
extern "C" T* fn_00033138(M*, u32, int);
extern "C" void fn_0004ee0c(N*, Y*, u32, int, const char*, int);
extern "C" F* fn_00073a50();
extern "C" float fn_0008bff8(F*, const char*, int);
extern "C" void fn_0004dc64(N*, Y*, u32, int, u16);
static inline const char* nm(M* m, u32 h) { T* t = fn_00033138(m, h, 1); if (t && t->k0) return t->k0; return ""; }
extern "C" int fn_00626844(S* s, const N* n0, u32 a, u32 b, s8 t) { u16 w = 0; if (n0) { Y* y = n0->k404; N* n = (N*)n0; M* m = (M*)(s->k36 + 4016); u32 h; switch (t) { case 0: h = hs("mm_friend_tab_00"); break; case 1: h = hs("mm_friend_tab_01"); break; case 2: h = hs("mm_friend_tab_03"); break; case 3: h = hs("mm_friend_tab_02"); break; default: h = 0; break; } fn_0004ee0c(n, y, b, 0, nm(m, h), 0); F* f = fn_00073a50(); w = (int)(fn_0008bff8(f, nm(m, h), 0) + 32.0f); fn_0004dc64(n, y, a, 2, w); } return w; }
