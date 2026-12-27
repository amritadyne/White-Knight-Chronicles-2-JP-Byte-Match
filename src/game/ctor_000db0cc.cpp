#include "wkc2.h"
extern "C" void stub_any();
#include "wkc2_ref.h"
struct Bb { char q[4]; Bb() __asm__("fn_000c3844"); virtual ~Bb() __asm__("fn_000c3960"); virtual void k(); };
struct M { char c[32]; M() __asm__("fn_000d8d54"); ~M() __asm__("fn_000d90b8"); };
struct D_000db0cc : Bb { M m; Res a, b; bool f48; D_000db0cc(); virtual ~D_000db0cc(); virtual void k(); };
D_000db0cc::D_000db0cc() { f48 = 0; a = Res(); b = Res(); }
struct D_000db978 : Bb { M m; Res a, b; bool f48; D_000db978(); virtual ~D_000db978(); virtual void k(); };
D_000db978::D_000db978() { f48 = 0; a = Res(); b = Res(); }
