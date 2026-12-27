#include "wkc2.h"
struct part { char p0[72]; }; struct cache_entry { u8 st[4]; u32 b0 : 8; u32 n : 8; u32 b1 : 9; u32 on : 1; u32 b2 : 6; char p[216]; u32 key; u16 next, at; };
struct cache_block { cache_entry* base; u32 f_4; };
struct cache_list { u16 first, last, count; };
struct handle_cache {
    cache_list used, free;
    cache_block* block;
    int table;
    cache_entry* entry(u16 i) { return i != 0 ? &block->base[i - 1] : 0; }
    cache_entry* first() { return entry(used.first); }
    u16* indices() { return (u16*)((u32)block->base + table); }
    u16* slot(u32 i) { return indices() + i; }
    u32 find(u32 count, u32 key) {
        if (count != 0) {
        u32 hi = count - 1; u32 lo = 0;
        while (lo <= hi) {
            int mid = lo + ((hi - lo) >> 1);
            cache_entry* e = entry(indices()[mid]);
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
extern "C" void fn_002362b4(handle_cache* c, u16 key) { cache_entry* e = c->lookup(key); if (e) e->on = 1; }
