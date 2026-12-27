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
    cache_entry* entry(u16 i) { if (i == 0) return 0; return &block->base[i - 1]; }
    cache_entry* first() { return entry(used.first); }
    static cache_entry* entry_of(cache_entry* base, u16 i) { return i != 0 ? &base[i - 1] : 0; }
    u16* indices() { return (u16*)((u32)block->base + table); }
    u16* slot(u32 i) { return indices() + i; }
    cache_entry* at(u32 i) { return entry(*slot(i)); }
    u32 find(u32 count, u32 key) {
        if (count != 0) { char* t = (char*)indices(); cache_entry* base = block->base;
        u32 hi = count - 1; u32 lo = 0;
        int mid = 0;
        while (hi >= lo) {
            int mid = (int)lo + (int)((hi - lo) >> 1);
            cache_entry* e = entry(((u16*)t)[mid]);
            if (e->key == key) {
                while (mid > 0) { u16 i = ((u16*)t)[mid - 1]; if (entry(i)->key != key) break; mid--; }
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
    cache_entry* lookup(u32 key) { if (entry(used.first) == 0) return 0;u32 i = find(used.count, key);if (i >= used.count) return 0; return at(i); }
};
struct owner { char pad_0[64]; handle_cache cache; };
extern "C" handle fn_001f1e80(owner* s, u32 key) {
    handle_cache& c = s->cache; cache_entry* e = c.lookup(key);if (e == 0) return handle(); return e->value;
}
