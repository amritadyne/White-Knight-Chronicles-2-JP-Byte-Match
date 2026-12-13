#include "wkc2.h"
extern "C" {
struct range_00b8b6c8 { s64 lo; s64 hi; };
u32 fn_00b8b6c8(s64* a0, range_00b8b6c8* a1) { s64 x = *a0; if (a1->lo > x) return 0; bool out = x > a1->hi; return !out; }
}
