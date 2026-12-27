#include "wkc2_ref.h"
extern "C" void fn_00032f00(u32);
struct P_00209384 { u32* p;  void free() { if (p) { fn_00032f00(*p); p = 0; } } P_00209384() { p = 0; } ~P_00209384() { free(); } };
extern "C" void fn_00bf4480(void*);
struct Z_00209384 { ~Z_00209384() {} }; struct D_00209384 { P_00209384 a; int n; int m; P_00209384 b; ~D_00209384(); };
D_00209384::~D_00209384() { fn_00bf4480(&a); n = 0; }
