// Lookup in a cache sorted by key (binary search over 16-bit entry numbers).
#include "wkc2.h"
extern "C" void fn_00032e9c(void*);
struct counted { void* o; u32 c; void add() { fn_00032e9c(o); } };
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
    cache_entry* entry(u16 i) { return i != 0 ? &block->base[i - 1] : 0; }
    cache_entry* first() { return entry(used.first); }
    static cache_entry* entry_of(cache_entry* base, u16 i) { return i != 0 ? &base[i - 1] : 0; }
    u16* indices() { return (u16*)((char*)block->base + table); }
    u16* slot(u32 i) { return indices() + i; }
    cache_entry* at(u32 i) { return entry(*slot(i)); }
    u32 find(u32 count, u32 key) {
        if (count != 0) { char* t = (char*)indices(); cache_entry* base = block->base;
        u32 lo = 0; u32 hi = count - 1;
        int mid = 0;
        while (hi >= lo) {
            mid = lo; mid += (hi - lo) >> 1;
            cache_entry* e = entry(*slot(mid));
            if (key == e->key) {
                for (; mid > 0; mid--) if (entry(*((u16*)t + (mid - 1)))->key != key) break;
                return mid;
            }
            if (key < e->key) {
                if (mid <= 0) break;
                hi = mid - 1;
            } else {
                lo = mid + 1;
            }
        }
        }
        return 0xffff;
    }
    cache_entry* lookup(u32 key) { if (first() == 0) return 0;u32 i = find(used.count, key);return i < used.count ? at(i) : 0; }
};
struct owner { char pad_0[176]; handle_cache cache; };
extern "C" handle fn_001f2984(owner* s, u32 key) {
    handle_cache& c = s->cache; cache_entry* e = c.lookup(key);if (e == 0) return handle(); return e->value;
}
