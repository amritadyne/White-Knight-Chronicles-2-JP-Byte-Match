#include "wkc2.h"
extern "C" { int fn_00bc8a50(u32); int fn_00bc8ac0(u32); struct Q { char p[24]; u32 h; inline void go() { int r = fn_00bc8ac0(h); if (h != -1 && r != 0) { fn_00bc8a50(h); h = -1; } } inline bool ok() { return fn_00bc8ac0(h) != 0; } }; struct A { char p[272]; Q q; };
extern "C" void fn_00842978(A* a) { a->q.go(); } }
