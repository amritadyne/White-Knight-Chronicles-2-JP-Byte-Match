#include "wkc2.h"
struct S;
extern "C" { static void __attribute__((noinline)) stub_008c17b0(S* a0) { __asm__ volatile ("" : : "r"(a0)); } }
struct I { u32 a; void* b; }; struct T { char z[4320]; float a, b; }; struct G { char z[96]; T* t; }; extern G* g_014fae3c;
extern "C" { I* fn_00bc8a10(void*, int); u32* fn_00bc8b10(void*, void*); void fn_00bc8a90(void*, void*); int fn_00bc80e0(void*, void*, int); void fn_0083496c(T*); struct S { char p[272]; char items[4088]; u32 last; };
extern "C" int fn_008c193c(S* s, int id, void* key, int n) { stub_008c17b0(s); I* item = fn_00bc8a10(s->items, id); T* t = g_014fae3c->t; t->a = 0.1f; t->b = 0.1f; fn_0083496c(t); if (item && item->b) { if (key) { u32* v = fn_00bc8b10(s->items, key); if (v) s->last = *v; } fn_00bc8a90(s->items, item->b); fn_00bc80e0(s->items, item->b, n); } return 1; } }
