#include "wkc2.h"
#include "wkc2.h"
struct I { int z; const char* f; }; struct S { char z[344]; char items[8272]; u32 last; }; extern "C" { u32* fn_00bc8b10(char*, void*); void fn_00bc8a90(char*, const char*); void fn_00bc80e0(char*, const char*, s64); }
extern "C" int fn_008f8964(S* s, I* it, void* key, int n) { if (it && it->f) { if (key) { u32* v = fn_00bc8b10(s->items, key); if (v) s->last = *v; } fn_00bc8a90(s->items, it->f); fn_00bc80e0(s->items, it->f, n); return 1; } return 0; }
