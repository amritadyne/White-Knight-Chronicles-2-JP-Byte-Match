#include "wkc2.h"
struct E { char z[20]; }; struct O { char z[52]; u32 cur; char z1[44]; u32 n; char z2[56]; E* arr; E* at(u32 i) { if (i < n && arr) return arr + i; return 0; } E* at2(u32 i) { return n > i ? arr ? &arr[i] : 0 : 0; } };
extern "C" {
static O* __attribute__((noinline)) stub_005aa354(u32 a0) { O* r; __asm__ volatile ("" : "=r"(r) : "r"(a0)); return r; }
void* fn_005b0908(void*); void* fn_005b05c8(void*); u32 fn_005afd48(void*, void*);
extern "C" int fn_005aa948(void* s, int z, u32 h) { O* o = stub_005aa354(h); u32 k = fn_005afd48((char*)o + 8, fn_005b05c8(fn_005b0908(s))); if (o->n > k && o->arr && &o->arr[k]) { o->cur = k; *(u8*)((char*)o + 56) = 0; return 1; } return 0; } }
