#include "wkc2.h"
extern "C" { int fn_0105af08(void*, int); void fn_0105af28(void*); void* fn_00bc2f30(void*, int, unsigned long); void* fn_00bc2ee0(void*, const void*, unsigned long); char* fn_00bc31f0(char*, const char*); unsigned long fn_00bc2f00(const char*); char* fn_00bc2f10(char*, const char*, unsigned long); int fn_00bc36d0(const char*, const char*, unsigned long); }
struct E { u32 k0, k4, k8, k12; s8 b16; };
extern "C" static E* __attribute__((noinline)) stub_0011d320(void* p0, int p1) { E* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
extern "C" static void __attribute__((noinline)) stub_0011d378(void* p0, int p1, int p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); }
extern "C" static void __attribute__((noinline)) stub_0011d428(void* p0, int p1, int p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); }
extern "C" static E* __attribute__((noinline)) stub_0011d220(void* p0, u32 p1, int p2, int p3, int p4, int p5, int p6) { E* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2), "r"(p3), "r"(p4), "r"(p5), "r"(p6)); return r; }
struct R { char d[224]; void* k224; u32 z; }; extern "C" { int fn_00bc5510(void*, void*, void*); extern char g_01384340[]; }
struct S { char p[16656]; u32 k16656; char p1[3732]; char lk[780]; char k21172[24]; u32 k21196; };
extern "C" int fn_00122b80(S* s, void* a) { R m; if (!a) return 0; E* e = stub_0011d320(s, 7); if (e) return 0; fn_00bc2ee0(&m, a, 232); m.k224 = e; int r = fn_0105af08(s->lk, 0); if (r) { stub_0011d428(s, 0, 4420); return 0; } stub_0011d378(s, 0, 4420); r = fn_00bc5510(&m, g_01384340, s->k21172); if (r) { stub_0011d428(s, r, 4420); fn_0105af28(s->lk); return 0; } fn_0105af28(s->lk); E* q = stub_0011d220(s, s->k21196, 0, 7, 0, 0, 0); if (!q) return 0; q->b16 = -1; s->k16656 = r; return 1; }
