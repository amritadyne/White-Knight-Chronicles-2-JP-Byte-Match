#include "wkc2.h"
struct W { char p[2012]; u32 z : 29, b : 1, a : 1, y : 1; }; struct K { char p[21216]; W o; }; struct M { char p[856012]; K* k; char q[1248]; int x; W* w() { return k ? &k->o : 0; } }; struct G { char p[128]; M* m; };
extern G* g_014a54b8; struct R { int z; u16 y; u16 a; u8 b, c; }; extern "C" u8 fn_00321d04(void*); extern "C" { static void* __attribute__((noinline)) stub_002e4124(void* p0, void* p1) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } } 
extern "C" void fn_002f4e74(void* s, void* t, R* r) { void* p = stub_002e4124(s, t); if (p && fn_00321d04(p)) { W* w = g_014a54b8->m->w(); if (w && w->a) return; } r->a = 3370; r->b = 0; r->c = 0; }
