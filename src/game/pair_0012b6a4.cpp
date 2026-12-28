#include "wkc2.h"
struct E { int h; u32 on; u8 z; char b[35]; u32 w; }; struct E2 { u32 a[12]; void clr() { a[0]=0; a[1]=0; a[2]=0; a[3]=0; a[4]=0; a[5]=0; a[6]=0; a[7]=0; a[8]=0; a[9]=0; a[10]=0; a[11]=0; } }; struct S { E e[20]; E* fnd() { for (int i = 0; i < 20; i++) if (!e[i].on) return &e[i]; return 0; } }; extern "C" int fn_01057d88(int, void*, void*, int, int); extern "C" static bool __attribute__((noinline)) stub_0012b638(S* p0, E* p1, int p2) { bool r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2)); return r; }

extern "C" {
extern "C" int fn_0012b6a4(S* s, int k, void* a) { S* qs_ = s; E* e = qs_->fnd(); if (!e) return 0; ((E2*)e)->clr(); if (!stub_0012b638(qs_, e, k)) return 0; if (fn_01057d88(e->h, a, e->b, 0, 0)) return 0; e->on = 1; return e->h; }
}
