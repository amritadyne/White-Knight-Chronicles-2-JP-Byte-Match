#include "wkc2.h"
extern "C" void stub_any();
#include "wkc2.h"
extern "C" void stub_any();
struct Bk; struct Hp { Bk* first; u32 w4, w8; Bk* cur; s8 z16, z20; u8 n; s8 used; s8 cat; u32 cnt[32]; u32 sz[32]; };
struct Al { u32 n, bytes; }; extern Al al __asm__("lbl_al");
extern "C" { void* fn_00bcdf30(u32, u32); void fn_00bcdc40(void*); int fn_01058cc8(u32, u32*); }
struct Bk { void* addr; u32 off; u32 size; u32 rc; int w16; int w20; void* lo; u32 hi; Bk* next; Bk* prev; Hp* heap; void* w44; u32 w48; inline void init() { w48 = 0; next = 0; addr = 0; off = 0; size = 0; rc = 0; lo = 0; hi = 0; w16 = 0; w20 = 0; heap = 0; prev = 0; w44 = 0; } void* operator new(__SIZE_TYPE__ n) { al.n++; al.bytes += n; return fn_00bcdf30(16, n); } void operator delete(void* p, __SIZE_TYPE__ n) { fn_00bcdc40(p); al.bytes -= n; al.n--; } };
static inline Bk* nb() { al.n++; al.bytes += 52; return (Bk*)fn_00bcdf30(16, 52); }
void f(Hp* h, u32 base, u32 size, int x) { Bk* b = nb(); b->init(); h->w4 = x; b->lo = (void*)base; b->hi = size + base; h->first = b; h->cur = b; }
// as ._Z1fP2Hpjji 00b89f90
