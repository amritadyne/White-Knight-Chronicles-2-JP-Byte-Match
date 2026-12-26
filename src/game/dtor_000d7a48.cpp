#include "wkc2.h"
extern "C" void stub_any();
#include "wkc2_ref.h"
struct M { char c[12]; ~M() __asm__("fn_00be0418"); };
struct S_000d7a48 { char p[176]; Res a, b; char q[20]; Ref<2> c; char z[12]; Ref<2> d; };
struct D_000d7a48 { char z0[4]; M m; S_000d7a48 s; virtual ~D_000d7a48(); virtual void k(); };
D_000d7a48::~D_000d7a48() { }
struct S_000d7d40 { char p[176]; Res a, b; char q[20]; Ref<2> c; char z[12]; Ref<2> d; };
struct D_000d7d40 { char z0[4]; M m; S_000d7d40 s; virtual ~D_000d7d40(); virtual void k(); };
D_000d7d40::~D_000d7d40() { }
