#include "wkc2.h"
#include "wkc2_ref.h"
extern "C" void fn_000bf800(void*);
struct Bs { char p[264]; Bs() __asm__("fn_000bf7c0"); virtual ~Bs() __asm__("fn_000bf80c"); virtual void k(); void fin() { fn_000bf800(this); } };
struct X : Bs { void* self; X(void* o) { self = o; } virtual ~X() { fin(); } virtual void k(); };
struct Ow { void* p; ~Ow() { if (p) { fn_00bc3750(p); p = 0; } } }; struct Rl { void* p; ~Rl() { if (p) { fn_00bc3740(p); p = 0; } } };
struct D_006a79d4 { X x; char g272[8]; Ow a, b; int z; Ref<2> r; char g296[512]; Rl l; ~D_006a79d4(); };
D_006a79d4::~D_006a79d4() { }
