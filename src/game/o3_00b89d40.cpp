#include "wkc2.h"
extern "C" void stub_any();
#include "wkc2.h"
extern "C" void stub_any();
struct Bk_00b89d40; struct Hp_00b89d40 { Bk_00b89d40* first; u32 w4, w8; Bk_00b89d40* cur; u32 z16, z20; u32 n; u32 used; u32 cat; u32 cnt[32]; u32 sz[32]; };
struct Al_00b89d40 { u32 n, bytes; }; extern Al_00b89d40 al __asm__("lbl_al");
extern "C" { void* fn_00bcdf30(u32, u32); void fn_00bcdc40(void*); int fn_01058cc8(u32, u32*); }
struct Bk_00b89d40 { u32 addr; u32 off; u32 size; int rc; u32 w16; u32 w20; u32 lo; u32 hi; Bk_00b89d40* next; Bk_00b89d40* prev; Hp_00b89d40* heap; u32 w44; Bk_00b89d40* w48; inline void init() { next = 0; prev = 0; addr = 0; off = 0; size = 0; rc = 0; lo = 0; hi = 0; w16 = 0; w20 = 0; heap = 0; w44 = 0; w48 = 0; } void* operator new(__SIZE_TYPE__ n) { al.n++; al.bytes += n; return fn_00bcdf30(16, n); } void operator delete(void* p, __SIZE_TYPE__ n) { fn_00bcdc40(p); al.n--; al.bytes -= n; } };
static inline Bk_00b89d40* nb() { al.n++; al.bytes += 52; return (Bk_00b89d40*)fn_00bcdf30(16, 52); }
Bk_00b89d40* f_00b89d40(Hp_00b89d40* h, u32 size, u32 align) { if (!h->first) return 0; Bk_00b89d40* b = nb(); if (!b) return 0; b->init();size = (size + align - 1) & -align; Bk_00b89d40* p = h->cur; for (int i = 0; i < 2; i++) { for (; p; p = p->next) { u64 a = p->lo; u64 m = a % (u64)align; if (m) a += align - m; if (a <= p->hi && p->hi - a >= size) { b->lo = a + size; b->hi = p->hi; b->addr = a; p->hi = a; b->next = p->next; if (b->next) b->next->prev = b; p->next = b; b->prev = p; fn_01058cc8(b->addr, &b->off); b->w16 = h->w4; b->size = size; h->n++; h->used += size; h->cnt[h->cat]++; h->sz[h->cat] += size; h->cur = b; b->heap = h; return b; } } p = h->first; } return 0; }
// as ._Z10f_00b89d40P11Hp_00b89d40jj 00b89d40
