#include "wkc2.h"
extern "C" void stub_any();
extern "C" int fn_00bcbda0(void*);
extern "C" void fn_00bcbdb0(void*, u16);
struct Al { virtual void a(); virtual void f(int, u32, u32, u32); }; extern "C" Al* g_0150c410; struct Rt { u32 f4, f8, f12; virtual ~Rt() {} virtual void k(); void operator delete(void* p) { Rt* r = (Rt*)p; g_0150c410->f(0, r->f12, r->f4, r->f8); } }; 
struct WB { int a[14]; virtual ~WB() __asm__("fn_0093900c"); virtual void k(); };
struct W1 : WB { virtual ~W1() {} virtual void k(); };
struct W2 : WB { virtual ~W2() {} virtual void k(); };
struct W3 : WB { virtual ~W3() {} virtual void k(); };
struct D_0093a684 : Rt { void* f16; void* f20; W1 a; int w[(84-24-sizeof(W1))/4]; W2 b; int w2[(228-84-sizeof(W2))/4]; W3 c; virtual ~D_0093a684(); virtual void k(); };
D_0093a684::~D_0093a684() { fn_00bcbdb0(f20, fn_00bcbda0(f16)); }
