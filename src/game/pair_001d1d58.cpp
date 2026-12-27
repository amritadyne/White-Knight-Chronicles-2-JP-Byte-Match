#include "wkc2.h"
template <int N> struct header_decls : header_decls<N - 1> {};
template <> struct header_decls<0> {};
template struct header_decls<1>;
struct cache_entry { u32 a, b; u32 bits; u32 key; u16 next, at; }; struct cache_block { cache_entry* base; u32 f_4; }; struct cache_list { u16 first, last, count; };
struct cache { cache_list used, free; cache_block* block; u32 table;
    cache_entry* entry(u16 i) { return i != 0 ? &block->base[i - 1] : 0; }
    cache_entry* first() { return entry(used.first); }
    u16* indices() { return (u16*)((char*)block->base + table); }
    cache_entry* at(u32 i) { return entry(indices()[i]); }
    u32 find(u32 count, u32 key) { if (count == 0) return 0xffff; u32 lo = 0; u32 hi = count - 1; int mid = 0; while (lo <= hi) { mid = lo + ((hi - lo) >> 1); cache_entry* e = entry(indices()[mid]); if (key == e->key) { for (; mid > 0; mid--) if (entry(indices()[mid - 1])->key != key) break; return mid; } if (key < e->key) { if (mid <= 0) break; hi = mid - 1; } else { lo = mid + 1; } } return 0xffff; }
    cache_entry* lookup(u32 key) { if (first() == 0) return 0; u32 i = find(used.count, key); return i < used.count ? at(i) : 0; }
    u32 index(cache_entry* e) { return ((u32)e - (u32)block->base) / sizeof(cache_entry); } cache_entry* raw(u16 i) { return block->base ? &block->base[i] : 0; }
};
struct S { char p[1632]; cache c; char q[1884 - 1652]; u16 idx, n; cache_entry* raw(u16 i) { return c.block->base ? &c.block->base[i] : 0; } }; extern "C" { static u32 __attribute__((noinline)) stub_001d1c78(S* s) { u32 r; __asm__ volatile ("" : "=r"(r) : "r"(s)); return r; } }
#define RAW s->raw
extern "C" void fn_001d1d58(S* s, u32 key) { s->idx = 0; s->n = 0; cache_entry* e = s->c.lookup(key); if (e) { s->idx = s->c.index(e); u32 m = stub_001d1c78(s); int k = 0; for (u32 i = 0; i < s->idx; i++) { if (m & RAW((u16)k)->bits) k++; } s->n = k; } }
