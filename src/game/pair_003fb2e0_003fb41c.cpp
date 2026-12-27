#include "wkc2.h"
#include "wkc2_vmath.h"
extern "C" { extern u32 g_any;
struct Pl; struct En;Pl* __attribute__((noinline)) stub_003f9d04(void* a, void* b) { g_any++; return (Pl*)g_any; }
void __attribute__((noinline)) stub_003fb270(void* a, void* b, void* c) { g_any++; }
}

extern "C" { void fn_00bc3740(void*); void* fn_00bc2f30(void*, int, u32); void fn_00bc8af0(void*, const void*, int) __attribute__((nothrow)); }
struct En { u32 id; u32 v[4]; }; struct Pl { int a, b; En e[24]; u8 n; };
extern "C" void fn_003fb41c(void* o, void* k, bool f) { Pl* p = stub_003f9d04(o, k); if (!p) return; if (f) { fn_00bc2f30(p, 0, sizeof(Pl)); return; } En b; __builtin_memset(&b, 0, sizeof(b)); for (int i = 0; i != p->n; i++) if (p->e[i].id == 0x4DBD6F9C) { b = p->e[i]; break; } stub_003fb270(o, p, &b); }
