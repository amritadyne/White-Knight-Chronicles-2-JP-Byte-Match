#include "wkc2.h"
struct menu_item { u32 f_0; void* f_4; };
extern "C" { extern u32 g_any; menu_item* fn_00bc8a10(void*, int); u32* fn_00bc8b10(void*, void*); void fn_00bc8a90(void*, void*); int fn_00bc80e0(void*, void*, int); struct S { char p[272]; char items[4060]; u32 last; }; void __attribute__((noinline)) stub_008f3b74(S*) { g_any++; }
extern "C" int fn_008f3f68(S* s, int id, void* key, int n) { stub_008f3b74(s); menu_item* item = fn_00bc8a10(s->items, id); if (item && item->f_4) { if (key) { u32* v = fn_00bc8b10(s->items, key); if (v) s->last = *v; } fn_00bc8a90(s->items, item->f_4); fn_00bc80e0(s->items, item->f_4, n); } return 1; } }
