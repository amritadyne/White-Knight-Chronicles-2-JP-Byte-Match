#include "wkc2.h"
template <class T, class U> static inline void stc_(T& d, const U& v) { d = (T)v; }
struct B { virtual ~B(); B() __asm__("fn_000c3844"); u8 q[68]; };
struct E : B { int k72; union { void* k76; s8 u76985_0; }; union { u32 k80; char u140777_0; }; union { s8 r[128]; char u526615_0; }; E() { clr(); } virtual ~E(); void clr() { stc_(k72, 0); stc_(k76, 0); stc_(k80, 0); } };
struct D_004cd0b8 { union { u8 u160450_0; s8 p[48]; }; E e[15]; bool q0[16]; u16 h3244, h3246; union { u8 q1[16]; s8 u821502_0; }; bool b3264, b3265; u32 k3268; D_004cd0b8(); bool b3272; float f3276, f3280; int k3284, k3288, k3292, k3296; u32 k3300; };
D_004cd0b8::D_004cd0b8() : h3244(0), h3246(0), b3264(1), b3265(0), k3268(0), b3272(1), f3276(4.0f), f3280(1.0f), k3284(0), k3288(0), k3292(0), k3296(0), k3300(-1) {}
