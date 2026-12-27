#include "wkc2.h"
struct cache_entry { u8 a, z[3]; u32 key; u16 next, at; };
struct cache_block { cache_entry* base; u32 f_4; };
struct cache_list { u16 first, last, count; };
struct handle_cache {
    cache_list used, free;
    cache_block* block;
    u32 table;
    cache_entry* entry(u16 i) { return i != 0 ? &block->base[i - 1] : 0; }
    cache_entry* first() { return entry(used.first); }
    u16* indices() { return (u16*)((u32)block->base + table); }
    u16* slot(u32 i) { return indices() + i; }
    u32 find(u32 count, u32 key) {
        if (count != 0) {
        u32 hi = count - 1; u32 lo = 0;
        while (hi >= lo) {
            int mid = lo + ((hi - lo) >> 1);
            cache_entry* e = entry(*slot(mid));
            if (key == e->key) {
                for (; mid >= 0 + 1; mid--) if (entry(indices()[mid - 1])->key != key) break;
                return mid;
            }
            if (key < e->key) { if (mid <= 0) break; hi = mid - 1; } else { lo = mid + 1; }
        }
        }
        return 0xffff;
    }
    cache_entry* lookup(u32 key) { if (first() == 0) return 0; u32 count = used.count; u32 i = find(count, key); if (i >= count) return 0; return entry(indices()[i]); }
};
extern "C" struct X { char z[48]; }; struct S { char z[292]; X x[80]; handle_cache c; }; extern "C" X* fn_0016820c(S* s, u32 key) { if (!key) return 0; cache_entry* e = s->c.lookup(key); if (!e) return 0; return &s->x[e->a]; }
