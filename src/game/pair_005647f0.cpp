#include "wkc2.h"
struct Ob { u32 t[40]; }; extern "C" { u8 fn_00570700(int, u32); u16 fn_00570738(int, u32); }
extern "C" {
extern "C" u32 fn_005647f0(int s, Ob* o) { int n = 0; for (int i = 0; i < 40; i++) if (fn_00570700((int)s, i) == 2 && fn_00570738((int)s, i)) { if (o) o->t[n] = i; n++; } return n; }
}
