#include "wkc2.h"
struct S { char p[16]; int st; char q[40]; u8 a, b, c; }; extern "C" void fn_000e82e0(); extern "C" int fn_000e947c(void*, void (*)(), void*, int, int, int, const char*);
extern "C" int fn_000e8200(S* s) { s->st = -5; s->a = 1; s->b = 1; s->c = 0; int r = fn_000e947c(s, fn_000e82e0, s, 800, 16384, 1, "Dmux"); return r > 0 ? 0 : r; }
