#include "wkc2.h"
struct Fl { char c[528]; }; extern u8 g_01429064[];
extern "C" void fn_0003dd04(Fl*);
extern "C" void fn_0003f364(Fl*, const char*, void*);
extern "C" u8 fn_0003dda0(Fl*, int);
struct K320; struct EE { char p[320]; K320* k320; }; struct E8 { char p[8]; EE* k8; }; struct W1 { char p[108]; E8* k108; }; extern W1* g_014a54b8;
extern "C" u16 fn_003e2b00(K320*);
extern "C" u16 fn_003e2b38(K320*);
struct S { char p[8]; s8 b8, b9, b10, b11; const char* k12; };
extern "C" bool fn_004a9e90(S* s) { K320* k = g_014a54b8->k108->k8->k320; u16 r = 0; if (s->b8 > 0 && fn_003e2b00(k) != 0) { r = 1; if (fn_003e2b00(k) >= s->b8) r = 0; } if (s->b9 > 0 && fn_003e2b00(k) != 0 && fn_003e2b00(k) > s->b9) r |= 2; if (s->b10 > 0 && fn_003e2b38(k) > s->b10) r |= 4; if (s->b11 > 0 && fn_003e2b38(k) < s->b11) r |= 8; if (s->k12) { Fl f; fn_0003dd04(&f); fn_0003f364(&f, s->k12, g_01429064); if (!fn_0003dda0(&f, 0)) r |= 16; } return r == 0; }
