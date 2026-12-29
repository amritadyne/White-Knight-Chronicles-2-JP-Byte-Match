#include "wkc2.h"
extern u32 g_011aff30;
extern "C" u32 fn_000769b4(u32*, const char*, int, int, int, int);
static inline u32 hs(const char* s) { return fn_000769b4(&g_011aff30, s, 0, -1, 0, 0); }
struct K272; struct K76; struct EE { char p[76]; K76* k76; char q[192]; K272* k272; };struct E8 { char p[8]; EE* k8; }; struct W1 { char p[108]; E8* k108; char q[8]; struct K120* k120; }; extern W1* g_014a54b8;
struct M { char p[5197]; u8 b5197; }; struct E { u32 a, b; int c; }; struct S { char p[36]; M* k36; char q[152]; E e[21]; char r[10]; s16 h454; char t[36]; int k492; };
extern "C" void* fn_003fc9f8(K272*, u32);
extern "C" void fn_005eef7c(M*, u32);
extern "C" void fn_005f49e8(M*, int, int, int);

extern "C" void fn_0063d350(S* s) { E8* w = g_014a54b8->k108; if (!w) return; EE* e = w->k8; if (!e) return; K272* k = e->k272; if (!k || !e->k76) return; if (s->k492 == 1) { fn_005f49e8(s->k36, 25, 0, 0); return; } if (fn_003fc9f8(k, s->e[s->h454].b) == 0) { int c = s->e[s->h454].c; if (c == 2) { fn_005eef7c(s->k36, hs("mm_itlist_infobar_07")); return; } else if (c == 3) { fn_005eef7c(s->k36, hs("mm_itlist_infobar_10")); return; } else if (c == 4) { M* m = s->k36; if (m->b5197 == 0) fn_005eef7c(m, hs("mm_itlist_infobar_09")); else fn_005eef7c(m, hs("mm_itlist_infobar_08")); return; } else if (c == 5) { M* m = s->k36; if (m->b5197 == 0) fn_005eef7c(m, hs("mm_itlist_infobar_09")); else fn_005eef7c(m, hs("mm_itlist_infobar_08")); return; } else if (c == 6) { fn_005eef7c(s->k36, hs("mm_itlist_infobar_07")); return; } else if (c == 7) { M* m = s->k36; if (m->b5197 == 0) fn_005eef7c(m, hs("mm_itlist_infobar_09")); else fn_005eef7c(m, hs("mm_itlist_infobar_08")); return; } else { fn_005eef7c(s->k36, hs("mm_itlist_infobar_07")); return; } } else { fn_005eef7c(s->k36, hs("mm_itlist_infobar_07")); return; } }
