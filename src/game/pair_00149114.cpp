#include "wkc2.h"
typedef unsigned long long u64; typedef long long s64;
#define NI __attribute__((noinline))
struct mem_pool { u32 a, b, c; mem_pool(int) __asm__("fn_0002b48c"); }; void* operator new(__SIZE_TYPE__, mem_pool) throw() __asm__("fn_0002baf8"); void* operator new[](__SIZE_TYPE__, mem_pool) throw() __asm__("fn_0002ba04");
struct TS { int fd; TS(int f) : fd(f) {} }; struct T { char p[8]; TS* k8; TS* k12; }; struct AD { char p[16]; };
extern "C" { int fn_01058028(int); void* fn_00149400(); void* fn_001494d0(); void* fn_00149464(); void* fn_001494d8(); int fn_01057ea8(void*); int fn_01058008(void*, void*, void*); void fn_01057f68(int); void fn_01057f48(); void fn_00be7b04(void*, mem_pool, void*); }

struct AT { char p[44]; }; static inline TS* mk(void* a, void* b, AT* t) { if (fn_01057ea8(t) < 0) return 0; int f = fn_01058008(a, b, t); if (f < 0) return 0; TS* r = new(mem_pool(5)) TS(f); if (r) return r; fn_01057f68(f); return 0; }
static inline void dl(TS* p) { fn_00be7b04(p, mem_pool(5), p); }
extern "C" int fn_00149114(T* s) { if (fn_01058028(0) < 0) return 0; AT t; { void* a = fn_00149400(); void* b = fn_001494d0(); s->k8 = mk(a, b, &t); } { void* a = fn_00149464(); void* b = fn_001494d8(); s->k12 = mk(a, b, &t); } if (s->k8 && s->k12) return 1; if (s->k8) { dl(s->k8); s->k8 = 0; } if (s->k12) { dl(s->k12); s->k12 = 0; } fn_01057f48(); return 0; }