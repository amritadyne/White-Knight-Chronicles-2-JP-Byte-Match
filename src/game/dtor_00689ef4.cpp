#include "wkc2_ref.h"

struct Rt_00689ef4 { virtual ~Rt_00689ef4() {} };
extern "C" void fn_00bc3490(u32, u32);
struct S_00689ef4 { u32 a, b; void close() { u32 y = b, x = a; if (y && x) fn_00bc3490(y, x); b = 0; a = 0; } ~S_00689ef4() { close(); } };
struct D_00689ef4 : Rt_00689ef4 { char p[132]; S_00689ef4 s; virtual ~D_00689ef4(); };
D_00689ef4::~D_00689ef4() {}
// as ._ZN10D_00689ef4D1Ev 00689ef4
