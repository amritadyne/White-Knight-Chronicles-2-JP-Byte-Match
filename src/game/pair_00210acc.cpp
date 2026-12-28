#include "wkc2.h"
struct E { u8 k; char p[3]; u32 a; char q[136]; };
extern "C" {
extern "C" u16 fn_00210acc(E* e) { u16 n = 0; for (int i = 0; i < 32; i++, e++) if (e->a && e->k && e->k != 6) n++; return n; }
}
