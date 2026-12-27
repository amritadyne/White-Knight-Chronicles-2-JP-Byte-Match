#include "wkc2_ref.h"
extern "C" void fn_00032f00(u32);
struct P_0020958c { u32* p;  void free() { if (p) { fn_00032f00(*p); p = 0; } } P_0020958c() { p = 0; } ~P_0020958c() { free(); } };
extern "C" void fn_00bf44cc(void*);
struct Z_0020958c { ~Z_0020958c() {} }; struct D_0020958c { P_0020958c a; int n; int m; P_0020958c b; ~D_0020958c(); };
D_0020958c::~D_0020958c() { fn_00bf44cc(&a); n = 0; }
