// Lookup in a cache sorted by key (binary search over 16-bit entry numbers).
#include "wkc2.h"
struct counted { volatile u32 count; int add() { count++; return count; } };
struct handle {
    counted* p;
    handle() : p(0) {}
    handle(const handle& o) : p(o.p) { if (p) p->add(); }
};
struct cache_entry { handle value; u32 key; u16 next, at; };
struct cache_block { cache_entry* base; u32 f_4; };
struct cache_list { u16 first, last, count; };
struct handle_cache {
    cache_list used, free;
    cache_block* block;
    u32 table;
    cache_entry* entry(u16 i) { if (i != 0) return &block->base[i - 1]; return 0; }
    cache_entry* first() { return entry(used.first); }
    static cache_entry* entry_of(cache_entry* base, u16 i) { return i != 0 ? &base[i - 1] : 0; }
    u16* indices() { return (u16*)((u32)block->base + table); }
    u16* slot(u32 i) { return indices() + i; }
    cache_entry* at(u32 i) { return entry(*slot(i)); }
    u32 find(u32 count, u32 key) {
        if (count == 0) return 0xffff; cache_entry* base = block->base; {
        u32 hi = count - 1; u32 lo = 0;
        u32 mid;
        while (lo <= hi) {
            int half = (hi - lo) >> 1; int mid = half + (int)lo;
            cache_entry* e = entry(*(mid + indices()));
            if (key == e->key) {
                for (; mid > 0; mid--) if (entry(*(slot(mid) - 1))->key != key) break;
                return mid;
            }
            if (e->key > key) {
                if (mid <= 0) break;
                hi = mid - 1;
            } else {
                lo = mid + 1;
            }
        }
        }
        return 0xffff;
    }
    cache_entry* lookup(u32 key) { if (first() == 0) return 0;u32 count = used.count;u32 i = find(count, key);if (i < count) return at(i); return 0; }
};
struct owner { char pad_0[92]; handle_cache cache; };
extern "C" handle fn_001f2084(owner* s, u32 key) {
    handle_cache* c = &s->cache; cache_entry* e = c->lookup(key);if (e != 0) return e->value; return handle();
}
