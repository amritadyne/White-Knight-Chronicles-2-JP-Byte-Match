#include "wkc2_ref.h"

struct O { O() __asm__("fn_00034bf4"); ~O() __asm__("fn_00034dc8"); int p[3]; };
struct O2 { O2() __asm__("fn_00bc39e0"); int p[7]; };
extern "C" { u8 fn_0003511c(O*, void*, void*, int); void* fn_00034c08(O*); int fn_00034c10(O*); void* fn_010568a4(void*, void*, u32); }
extern "C" Res fn_00c27c60(void*, void* s) { O o; if (!fn_0003511c(&o, s, 0, 0)) return Res(0); O2 b; return Res(fn_010568a4(&b, fn_00034c08(&o), fn_00034c10(&o))); }
// as .fn_00c27c60 00c27c60
