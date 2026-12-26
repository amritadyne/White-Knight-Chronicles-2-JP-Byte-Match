extern "C" void stub_any();
#include "wkc2.h"
extern "C" void stub_any();
struct Bk; struct Hp { Bk* first; u32 w4, w8; Bk* cur; u32 z16, z20; u32 n; u32 used; u32 cat; u32 cnt[32]; u32 sz[32]; };
struct Al { u32 n, bytes; }; extern Al al __asm__("lbl_al");
extern "C" { void* fn_00bcdf30(u32, u32); void fn_00bcdc40(void*); int fn_01058cc8(u32, u32*); }
struct Bk { u32 addr, off, size; int rc; u32 w16, w20, lo, hi; Bk* next; Bk* prev; Hp* heap; u32 w44, w48; inline void init() { w48 = 0; next = 0; prev = 0; addr = 0; off = 0; size = 0; rc = 0; lo = 0; hi = 0; w16 = 0; w20 = 0; heap = 0; w44 = 0; } void* operator new(__SIZE_TYPE__ n) { al.n++; al.bytes += n; return fn_00bcdf30(16, n); } void operator delete(void* p, __SIZE_TYPE__ n) { fn_00bcdc40(p); al.n--; al.bytes -= n; } };
static inline Bk* nb() { al.n++; al.bytes += 52; return (Bk*)fn_00bcdf30(16, 52); }
void f(Hp* h, u32 base, u32 size, u32 x) { Bk* b = nb(); b->init(); h->w4 = x; b->lo = base; h->cur = b; h->first = b; b->hi = base + size; }
// as ._Z1fP2Hpjjj 00b89f90
