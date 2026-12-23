#include "wkc2_ref.h"

struct Rt_00689d64 { virtual ~Rt_00689d64() {} };
extern "C" void fn_00bc3490(u32, u32);
struct S_00689d64 { u32 a, b; void close() { u32 y = b, x = a; if (y && x) fn_00bc3490(y, x); b = 0; a = 0; } ~S_00689d64() { close(); } };
struct D_00689d64 : Rt_00689d64 { char p[132]; S_00689d64 s; virtual ~D_00689d64(); };
D_00689d64::~D_00689d64() {}
// as ._ZN10D_00689d64D0Ev 00689d64
