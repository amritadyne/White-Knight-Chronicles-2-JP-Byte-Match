#include "wkc2.h"
extern "C" void stub_any();
extern "C" void fn_00046278(void*);
extern "C" void fn_00bc3490(void*, void*);
struct Root { virtual ~Root() {} virtual void k(); };

struct U { u16 f0, f2, f4, f6; bool f8, f9; u16 f10, f12, f14; void set() {
f0=450;
f9=1;
f10=32;
f12=4;
f14=0;
f4=0;
f6=0;
f8=0;
f2=150;
} U() { set(); } };
struct Bf { void* p; void* q; Bf() { p = 0; q = 0; } void free() { void* a = q; void* b = p; if (a && b) fn_00bc3490(a, b); q = 0; p = 0; } ~Bf() { free(); } };
struct D_00689fa8 : Root { char p[32]; u32 f36; char o[76]; u32 f116; U u; Bf b; bool f144; D_00689fa8(); virtual void k(); };
D_00689fa8::D_00689fa8() {  f36 = 0; fn_00046278(o); f116=0;
f144=0;
}
struct D_0068a5dc : Root { char p[32]; u32 f36; char o[76]; u32 f116; U u; Bf b; bool f144; D_0068a5dc(); virtual void k(); };
D_0068a5dc::D_0068a5dc() {  f36 = 0; fn_00046278(o); f116=0;
f144=0;
}
