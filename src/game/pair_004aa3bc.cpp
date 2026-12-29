#include "wkc2.h"
struct K320; struct EE { char p[320]; K320* k320; }; struct E8 { char p[8]; EE* k8; }; struct W1 { char p[108]; E8* k108; }; extern W1* g_014a54b8; struct Fl { char c[528]; }; struct S { char p[4]; s8 b4, b5, b6, b7; const char* k8; }; extern char g_01429064[];
extern "C" u16 fn_003e2b00(K320*);
extern "C" u16 fn_003e2b38(K320*);
extern "C" void fn_0003dd04(Fl*);
extern "C" void fn_0003f364(Fl*, const char*, const char*);
extern "C" u8 fn_0003dda0(Fl*, int);

extern "C" bool fn_004aa3bc(S* s) { K320* k = g_014a54b8->k108->k8->k320; u16 r = 0; if (s->b4 > 0 && fn_003e2b00(k)) { if (fn_003e2b00(k) < s->b4) r |= 1; } if (s->b5 > 0 && fn_003e2b00(k)) { if (fn_003e2b00(k) > s->b5) r |= 2; } if (s->b6 > 0 && fn_003e2b38(k) > s->b6) r |= 4; if (s->b7 > 0) { if (fn_003e2b38(k) < s->b7) r |= 8; } else if (s->b6 <= 0) { if (fn_003e2b38(k)) r |= 32; } if (s->k8) { Fl f; fn_0003dd04(&f); fn_0003f364(&f, s->k8, g_01429064); if (!fn_0003dda0(&f, 0)) r |= 16; } return (u16)r == 0; }
