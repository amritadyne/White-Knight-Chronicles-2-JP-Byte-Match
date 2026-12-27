#include "wkc2.h"
struct S { int z; u32 a; u32 b; }; extern "C" int fn_01058c08(u32); extern "C" int fn_01058ba8(u32); extern "C" int fn_01058c48(); extern "C" int fn_010579e8(u32);
extern "C" int fn_00154124(S* s) { if (s->b) fn_01058c08(s->b); if (s->a) fn_01058ba8(s->a); fn_01058c48(); return fn_010579e8(0xf035); }
