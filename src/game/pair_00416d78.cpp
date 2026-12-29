#include "wkc2.h"
extern bool g_0152df47; extern const char g_01429064[]; struct Fl { char c[512]; }; struct W1 { char p[108]; struct T3* k108; char q[16]; struct D8* k128; char q2[20]; struct M152* k152; }; struct T3 { u32 a, b; struct T1* k8; }; extern W1* g_014a54b8;
struct L { char p[12]; int k12; }; struct T1 { char p[16]; L* k16; };
extern "C" void fn_0003dd04(Fl*);
extern "C" bool fn_0003f364(Fl*, const char*, const char*);
extern "C" bool fn_0003dda0(Fl*, int);
extern "C" int fn_004b12d4(L*, u32, u32*);
extern "C" u8 fn_004b116c(L*, u32);
extern "C" const char* fn_004b1350(L*, u32);
extern "C" void fn_004b11dc(L*, u32);
extern "C" void fn_00154298(M152*, int);
extern "C" int fn_00416d78(void* s, u32 id) { if (!g_0152df47) return 0; M152* m = g_014a54b8->k152; L* l = g_014a54b8->k108->k8->k16; int i = 0, r = 0; for (; i < l->k12; i++) { u32 v; if (fn_004b12d4(l, i, &v) == 0 && v == id && !fn_004b116c(l, i)) { const char* n = fn_004b1350(l, i); if (n) { Fl f; fn_0003dd04(&f); fn_0003f364(&f, n, g_01429064); if (fn_0003dda0(&f, 0)) { fn_004b11dc(l, i); fn_00154298(m, i); r++; } } } } return r; }
