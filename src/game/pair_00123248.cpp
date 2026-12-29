#include "wkc2.h"
extern "C" { int fn_0105af08(void*, int); void fn_0105af28(void*); void* fn_00bc2f30(void*, int, unsigned long); void* fn_00bc2ee0(void*, const void*, unsigned long); char* fn_00bc31f0(char*, const char*); unsigned long fn_00bc2f00(const char*); char* fn_00bc2f10(char*, const char*, unsigned long); int fn_00bc36d0(const char*, const char*, unsigned long); }
extern "C" static void __attribute__((noinline)) stub_0011d378(void* p0, int p1, int p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); }
extern "C" static void __attribute__((noinline)) stub_0011d428(void* p0, int p1, int p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); }
extern "C" static u8 __attribute__((noinline)) stub_0011f1b4(void* p0, void* p1) { u8 r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
struct Pm { u32 a, b; }; struct Cb { Pm z; void* f; };
struct M { char p[40]; u32 k40; char n44[32]; }; extern "C" { int fn_00bc5560(void*, void*, void*); extern char g_01384420[]; extern char g_013846d8[]; }
struct S { char p[16392]; u16 k16392; s8 b16394; char p1[157]; s8 b16552; char p2[3839]; char lk[780]; char k21172[22192]; u32 k43364; };
extern "C" int fn_00123248(S* s, u32 a, const char* n) { M m; if (s->b16394 == -1) return 0; fn_00bc2f30(&m, 0, 76); m.k40 = a; if (n) fn_00bc31f0(m.n44, n); int r = fn_0105af08(s->lk, 0); if (r) { stub_0011d428(s, 0, 4419); return 0; } stub_0011d378(s, 0, 4419); r = fn_00bc5560(&m, g_01384420, s->k21172); if (r) { stub_0011d428(s, r, 4419); s->b16394 = 0; fn_0105af28(s->lk); return 0; } fn_0105af28(s->lk); Cb c; __builtin_memset(&c, 0, 8); c.f = g_013846d8; stub_0011f1b4(s, &c); s->k16392 = r; s->b16394 = -1; s->k43364 = a; s->b16552 = -1; return 1; }
