#include "wkc2_ref.h"
extern "C" void fn_00032f00(u32);
struct P_00209488 { u32* p;  void free() { if (p) { fn_00032f00(*p); p = 0; } } P_00209488() { p = 0; } ~P_00209488() { free(); } };
extern "C" void fn_00bf4480(void*);
struct Z_00209488 { ~Z_00209488() {} }; struct D_00209488 { P_00209488 a; int n; int m; P_00209488 b; ~D_00209488(); };
D_00209488::~D_00209488() { fn_00bf4480(&a); n = 0; }
