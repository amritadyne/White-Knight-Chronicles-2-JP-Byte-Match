#include "wkc2.h"
typedef unsigned long long u64; typedef long long s64;
#define NI __attribute__((noinline))
extern "C" void fn_00bc3c80(void*);
extern "C" __attribute__((noinline)) u32 stub_000c4acc(u32 a0) { u32 r; fn_00bc3c80(0); __asm__ __volatile__("" : "=r"(r) : "r"(a0)); return r; }
extern "C" void fn_00bc3c80(void*);
extern "C" __attribute__((noinline)) u32 stub_000c4b50(u32 a0) { u32 r; fn_00bc3c80(0); __asm__ __volatile__("" : "=r"(r) : "r"(a0)); return r; }
extern "C" { void fn_00bc4660(u32, int, u32); void fn_00bc47c0(u32); } struct E { int t; u32 v; }; struct V { int c; int n; E* p; E* b() { return p; } E* e() { return p + n; } }; struct M { char p[16]; V v; };
extern "C" int fn_000c4da0(void* g, M* m, int z) { V* v = &m->v; if (v->n <= 0) return 0; if (z) fn_00bc47c0((u32)g); for (E* i = v->p, *e = v->p + v->n; i != e; i++) { switch (i->t) {
case 4: switch (i->v) { case 0: fn_00bc4660((u32)g, 14, 0); break; case 1: fn_00bc4660((u32)g, 14, 1); fn_00bc4660((u32)g, 15, 1029); break; case 2: fn_00bc4660((u32)g, 14, 1); fn_00bc4660((u32)g, 15, 1028); break; } break; case 5: fn_00bc4660((u32)g, 9, i->v); break; case 6: fn_00bc4660((u32)g, 1, i->v); break; case 7: fn_00bc4660((u32)g, 23, stub_000c4acc(i->v)); break; case 8: fn_00bc4660((u32)g, 24, i->v); break; case 9: fn_00bc4660((u32)g, 12, stub_000c4b50(i->v)); break; case 10: fn_00bc4660((u32)g, 2, i->v); break; case 11: fn_00bc4660((u32)g, 3, stub_000c4acc(i->v)); break; case 12: fn_00bc4660((u32)g, 13, i->v); break; } } return 1; }