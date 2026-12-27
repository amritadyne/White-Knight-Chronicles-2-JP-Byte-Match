#include "wkc2.h"
extern "C" void stub_any();
extern "C" int fn_00bcbda0(void*);
extern "C" void fn_00bcbdb0(void*, u16);
struct Rt { virtual ~Rt() {} virtual void k(); };
struct WB { int a[14]; virtual ~WB() __asm__("fn_0093900c"); virtual void k(); };
struct W1 : WB { virtual ~W1() {} virtual void k(); };
struct W2 : WB { virtual ~W2() {} virtual void k(); };
struct W3 : WB { virtual ~W3() {} virtual void k(); };
struct D_00939a00 : Rt { int z[3]; void* f16; void* f20; W1 a; int w[(84-24-sizeof(W1))/4]; W2 b; int w2[(228-84-sizeof(W2))/4]; W3 c; virtual ~D_00939a00(); virtual void k(); };
D_00939a00::~D_00939a00() { fn_00bcbdb0(f20, fn_00bcbda0(f16)); }
struct D_0093a7ec : Rt { int z[3]; void* f16; void* f20; W1 a; int w[(84-24-sizeof(W1))/4]; W2 b; int w2[(228-84-sizeof(W2))/4]; W3 c; virtual ~D_0093a7ec(); virtual void k(); };
D_0093a7ec::~D_0093a7ec() { fn_00bcbdb0(f20, fn_00bcbda0(f16)); }
