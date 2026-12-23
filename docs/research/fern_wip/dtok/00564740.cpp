#include "wkc2_ref.h"

struct X { char p[16]; X() __asm__("fn_00556538"); X(const X&); ~X() __asm__("fn_00556554"); };
extern "C" u8 fn_0055b318(void*);
extern "C" X __attribute__((noinline)) stub_00563dcc(void*, u16) { return X(); }
struct M { int a; u16 k; char p[16]; u16 z; };
extern "C" int fn_00564740(void* t, M* m) { int r = 1; if (m->k == 2) { X x = stub_00563dcc(t, m->z); r = fn_0055b318(&x); } return r; }
// as .fn_00564740 00564740
