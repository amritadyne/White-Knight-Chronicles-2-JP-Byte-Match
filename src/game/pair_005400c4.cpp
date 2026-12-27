#include "wkc2.h"
#include "wkc2_vmath.h"

extern "C" { void fn_00bc3740(void*); void* fn_00bc2f30(void*, int, u32); void fn_00bc8af0(void*, const void*, int) __attribute__((nothrow)); }
extern "C" { extern const vf4 g_011dc580; } struct Cam { char p[288]; Cam(const char*) __asm__("fn_00537038"); virtual ~Cam() __asm__("fn_00536340"); virtual void k(); }; struct P { float a, b, c; P(float, float, float) __asm__("fn_00071b5c"); }; struct S4 { float a, b, c, d; S4() : a(0.0f), b(0.0f), c(0.01f), d(5.0f) {} }; struct Vc { vf4 v; Vc() { v = (vf4){0.0f, 0.0f, 0.0f, 0.0f}; } Vc(const vf4& x) { v = x; } };
struct D_005400c4 : Cam { P p; Vc a; char q[16]; float f336, f340, f344, f348, f352, f356, f360, f364, f368, f372, f376, f380; int c, d; S4 s; float e, f; bool g; D_005400c4(); virtual ~D_005400c4(); virtual void k(); };
D_005400c4::D_005400c4() : Cam("WKBattleCamera"), p(80.0f, -1.57079637f, 0.0f), f336(1.83259571f), f340(1.04719758f), f344(100.0f), f348(-60.0f), f352(10.0f), f356(0.122173049f), f360(-0.52359879f), f364(1.79999995f), f368(0.150000006f), f372(0.0199999996f), f376(-0.52359879f), f380(0.0f), c(0), d(0), e(0.0f), f(0.0f), g(true) {}
