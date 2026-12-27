#include "wkc2.h"
extern "C" void stub_any();
extern "C" void* fn_00bcaa20(void*);
extern "C" int fn_00bcbda0(void*);
extern "C" void fn_00bcbdb0(void*, u16);
struct G { int a[2]; void* f8; };
extern "C" G* g_014fae3c;
struct Rt { virtual ~Rt() {} virtual void k(); };
struct WB { int a[35]; virtual ~WB() __asm__("fn_0093900c"); virtual void k(); };
struct W1 : WB { virtual ~W1() {} virtual void k(); };
struct W2 : WB { virtual ~W2() {} virtual void k(); };
struct D_009357bc : Rt { int z[3]; void* f16; void* f20; W1 a; W2 b; virtual ~D_009357bc(); virtual void k(); };
D_009357bc::~D_009357bc() { if (g_014fae3c->f8 && fn_00bcaa20(g_014fae3c->f8)) fn_00bcbdb0(f20, (u16)fn_00bcbda0(f16)); }
struct D_009358d8 : Rt { int z[3]; void* f16; void* f20; W1 a; W2 b; virtual ~D_009358d8(); virtual void k(); };
D_009358d8::~D_009358d8() { if (g_014fae3c->f8 && fn_00bcaa20(g_014fae3c->f8)) fn_00bcbdb0(f20, (u16)fn_00bcbda0(f16)); }
