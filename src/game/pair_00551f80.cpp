#include "wkc2.h"
struct W1 { char p[16]; float k16; char p1[88]; struct T3* k108; char p2[8]; struct M120* k120; u32 z; struct D8* k128; char q2[20]; struct M152* k152; }; struct T3 { u32 a; struct A4* k4; struct T1* k8; }; extern W1* g_014a54b8;
struct X { u32 p[3]; X(u32, u16) __asm__("fn_00563dcc"); ~X() __asm__("fn_00556554"); }; struct S { char p[8]; u32 k8; u16 k12; }; struct A4 { u32 a; struct B4* k4; }; struct T1 { char p[272]; A4* k272; }; struct B4 { char p[264]; struct C4 { char x[4]; } k264; }; struct R { char p[16]; u64 k16; }; struct E { int id; char p[16]; }; extern struct F* g_014dcb38;
extern "C" bool fn_0055b318(X*);
extern "C" bool fn_005594e0(X*);
extern "C" bool fn_00559300(X*);
extern "C" struct H1* fn_00559768(X*);
extern "C" R* fn_00238b28(F*, struct H1*);
extern "C" struct H2* fn_00559880(X*);
extern "C" int fn_003fb720(B4::C4*, struct H2*, E*);
extern "C" void fn_00551f80(S* s) { X x(s->k8, s->k12); if (!fn_0055b318(&x)) return; if (fn_005594e0(&x)) return; if (!fn_00559300(&x)) return; B4::C4* b = &g_014a54b8->k108->k8->k272->k4->k264; F* f = g_014dcb38; R* r = fn_00238b28(f, fn_00559768(&x)); if (!r) return; E e[24]; int n = fn_003fb720(b, fn_00559880(&x), e); for (int i = 0; i != n; i++) if (e[i].id == 0x4DBD6F9C) { r->k16 |= 0x100000000000ull; return; } }
