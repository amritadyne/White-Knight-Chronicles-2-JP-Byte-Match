#include "wkc2.h"
template <int N> struct header_decls : header_decls<N - 1> {};
template <> struct header_decls<0> {};
template struct header_decls<1>;
struct cache_entry { char p[24]; u32 key; u16 next, at; }; struct cache_block { cache_entry* base; u32 f_4; }; struct cache_list { u16 first, last, count; };
struct cache { cache_list used, free; cache_block* block; u32 table;
    cache_entry* entry(u16 i) { return i != 0 ? &block->base[i - 1] : 0; }
    cache_entry* first() { return entry(used.first); }
    u16* indices() { return (u16*)((char*)block->base + table); }
    cache_entry* at(u32 i) { return entry(indices()[i]); }
    u32 find(u32 count, u32 key) { if (count == 0) return 0xffff; u32 lo = 0; u32 hi = count - 1; int mid = 0; while (lo <= hi) { mid = lo + ((hi - lo) >> 1); cache_entry* e = entry(indices()[mid]); if (key == e->key) { for (; mid > 0; mid--) if (entry(indices()[mid - 1])->key != key) break; return mid; } if (key < e->key) { if (mid <= 0) break; hi = mid - 1; } else { lo = mid + 1; } } return 0xffff; }
    cache_entry* lookup(u32 key) { if (first() == 0) return 0; u32 i = find(used.count, key); return i < used.count ? at(i) : 0; }
    
};
extern "C" cache_entry* fn_00226984(cache* c, u32 key) { cache_entry* e = c->first(); if (e != 0) { u32 i = c->find(c->used.count, key); e = i < c->used.count ? c->at(i) : 0; } return e; }
