// Lookup in a cache sorted by key (binary search over 16-bit entry numbers).
#include "wkc2.h"
extern "C" void fn_00032e9c(void* o);
struct counted { void* object; u32 count; u32 add() { u32 r = ++count; return r; } };
struct handle {
    counted* p;
    handle() : p(0) {}
    handle(const handle& o) : p(o.p) { if (p != 0) { fn_00032e9c(p->object); } }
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
        if (count != 0) {cache_entry* base = block->base; u16* t = indices();
        u32 hi = count - 1; u32 lo = 0;
        int mid = 0;
        while (lo <= hi) {
            mid = lo + ((hi - lo) >> 1);
            cache_entry* e = entry_of(base, t[mid]);
            if (key == e->key) {
                for (; mid > 0; mid--) if (entry_of(base, t[mid - 1])->key != key) break;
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

    cache_entry* lookup(u32 key) { if (entry(used.first) == 0) return 0;u32 i = find(used.count, key);if (i >= used.count) return 0; return at(i); }
    handle get(u32 key) { cache_entry* e = lookup(key); if (e != 0) return e->value; return handle(); }
};
struct owner { char pad_0[348]; handle_cache cache; };
extern "C" handle fn_001f2db4(owner* s, u32 key) {
    cache_entry* e = s->cache.lookup(key); if (e == 0) return handle(); return e->value;
}
