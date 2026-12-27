#include "wkc2.h"
extern "C" struct P2 { u32 a, b; }; extern "C" void fn_00a3f318(u64, u32); extern "C" u64 fn_00a15200(u64 s, P2 p) { fn_00a3f318(s, p.a); return s; }
