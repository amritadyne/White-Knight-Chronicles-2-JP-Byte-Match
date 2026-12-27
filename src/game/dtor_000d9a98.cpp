#include "wkc2.h"
extern "C" void stub_any();
#include "wkc2_ref.h"
struct Bb { char q[4]; virtual ~Bb() __asm__("fn_000c3960"); virtual void k(); };
struct M { char c[32]; ~M() __asm__("fn_000d90b8"); };
struct S_000d9a98 { char p[176]; Res a, b; char q[20]; Ref<2> c; char z[12]; Ref<2> d; };
struct D_000d9a98 : Bb { M m; S_000d9a98 s; virtual ~D_000d9a98(); virtual void k(); };
D_000d9a98::~D_000d9a98() { }
struct S_000da500 { char p[176]; Res a, b; char q[20]; Ref<2> c; char z[12]; Ref<2> d; };
struct D_000da500 : Bb { M m; S_000da500 s; virtual ~D_000da500(); virtual void k(); };
D_000da500::~D_000da500() { }
