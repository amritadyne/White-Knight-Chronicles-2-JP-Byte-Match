#include "wkc2.h"
extern "C" void stub_any();
extern "C" void* fn_00bcaa20(void*);
extern "C" int fn_00bcbda0(void*);
extern "C" void fn_00bcbdb0(void*, u16);
struct G { int a[2]; void* f8; };
extern "C" G* g_014fae3c;
struct Al { virtual void a(); virtual void f(int, u32, u32, u32); }; extern "C" Al* g_0150c410; struct Rt { u32 f4, f8, f12; virtual ~Rt() {} virtual void k(); void operator delete(void* p) { Rt* r = (Rt*)p; g_0150c410->f(4, r->f12, r->f4, r->f8); } }; 
struct WB { int a[35]; virtual ~WB() __asm__("fn_0093900c"); virtual void k(); };
struct W1 : WB { virtual ~W1() {} virtual void k(); };
struct W2 : WB { virtual ~W2() {} virtual void k(); };
struct D_00935664 : Rt { void* f16; void* f20; W1 a; W2 b; virtual ~D_00935664(); virtual void k(); };
D_00935664::~D_00935664() { if (g_014fae3c->f8 && fn_00bcaa20(g_014fae3c->f8)) fn_00bcbdb0(f20, (u16)fn_00bcbda0(f16)); }
