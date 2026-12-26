#include "wkc2.h"
extern "C" void stub_any();
#include "wkc2_ref.h"
struct Bb { char q[12]; virtual ~Bb() __asm__("fn_000c3960"); virtual void k(); };
struct S_004c81b4 { char p[176]; Res a, b; char q[20]; Ref<2> c; char z[12]; Ref<2> d; };
struct D_004c81b4 : Bb { S_004c81b4 s; virtual ~D_004c81b4(); virtual void k(); };
D_004c81b4::~D_004c81b4() { }
struct S_004c8c3c { char p[176]; Res a, b; char q[20]; Ref<2> c; char z[12]; Ref<2> d; };
struct D_004c8c3c : Bb { S_004c8c3c s; virtual ~D_004c8c3c(); virtual void k(); };
D_004c8c3c::~D_004c8c3c() { }
