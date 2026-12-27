#include "wkc2.h"
struct R { int z[3]; u32 n : 14, y : 18; u16 o; void* at() { u32 k = o; return (char*)this + k; } }; struct Q { int z[2]; int h; }; extern "C" R* fn_00bded8c(void*); extern "C" { static u8 __attribute__((noinline)) stub_00207f18(void* p0, void* p1, u32 p2) { u8 r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2)); return r; } } 
extern "C" int fn_00208258(void* s, Q* q) { R* r = fn_00bded8c(&q->h); u8 v = 0; if (r) v = stub_00207f18(s, r->at(), r->n); return v; }
