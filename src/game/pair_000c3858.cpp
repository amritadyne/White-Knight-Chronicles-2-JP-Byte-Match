#include "wkc2.h"
#include "wkc2_vmath.h"

extern "C" { void fn_00bc3740(void*); void* fn_00bc2f30(void*, int, u32); void fn_00bc8af0(void*, const void*, int); }
struct Hd { void* p; ~Hd() { if (p) { fn_00bc3740(p); p = 0; } } }; struct D_000c3858 { Hd h; virtual ~D_000c3858(); virtual void k(); };
D_000c3858::~D_000c3858() {}
