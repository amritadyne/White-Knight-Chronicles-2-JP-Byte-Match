#include "wkc2.h"
struct E { char z[36]; u16 id; }; extern "C" { int fn_00bcb730(void*, u8); E* fn_00bcb740(void*, u8, u16); } extern "C" { static void* __attribute__((noinline)) stub_008f5bbc(void* a0) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(a0)); return r; } }
extern "C" { static void* __attribute__((noinline)) stub_008f571c(void* a0) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(a0)); return r; } }
extern "C" int fn_00bcb7d0(void*);
extern "C" int fn_008f5fb8(void* s) { u16 id = fn_00bcb7d0(stub_008f5bbc(s)); void* p = stub_008f571c(s); u8 t[3] = { 1, 2, 3 }; for (int i = 0; i < 3; i++) { u8 y = t[i]; u16 n = fn_00bcb730(p, y); for (u16 j = 0; j < n; j++) { E* e = fn_00bcb740(p, y, j); if (e && e->id == id) return y; } } return 0; }
