#include "wkc2_ref.h"

struct Rt_00689e40 { virtual ~Rt_00689e40() {} };
extern "C" void fn_00bc3490(u32, u32);
struct S_00689e40 { u32 a, b; void close() { u32 y = b, x = a; if (y && x) fn_00bc3490(y, x); b = 0; a = 0; } ~S_00689e40() { close(); } };
struct D_00689e40 : Rt_00689e40 { char p[132]; S_00689e40 s; virtual ~D_00689e40(); };
D_00689e40::~D_00689e40() {}
// as ._ZN10D_00689e40D1Ev 00689e40
