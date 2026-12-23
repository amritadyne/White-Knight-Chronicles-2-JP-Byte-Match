// Lookup in a cache sorted by key (binary search over 16-bit entry numbers).
#include "wkc2.h"

struct handle_id { u32 a, b; };
struct cache_entry { struct named_object* value; u32 key; u16 next, at; };
struct cache_block { cache_entry* base; u32 f_4; };
struct cache_list { u16 first, last, count; };
struct named_cache {
    cache_list used, free;
    cache_block* block;
    u32 table;
    u32 f_14, f_18;

    cache_entry* entry(u16 i) { return i != 0 ? &block->base[i - 1] : 0; }
    cache_entry* first() { return entry(used.first); }
    u16* indices() { return (u16*)((char*)block->base + table); }
    cache_entry* at(u32 i) { return entry(indices()[i]); }
    u32 find(u32 count, u32 key) {
        if (count == 0) return 0xffff;
        u32 lo = 0;
        u32 hi = count - 1;
        int mid = 0;
        while (lo <= hi) {
            mid = lo + ((hi - lo) >> 1);
            cache_entry* e = entry(indices()[mid]);
            if (key == e->key) {
                for (; mid > 0; mid--) if (entry(indices()[mid - 1])->key != key) break;
                return mid;
            }
            if (key < e->key) {
                if (mid <= 0) break;
                hi = mid - 1;
            } else {
                lo = mid + 1;
            }
        }
        return 0xffff;
    }
    cache_entry* lookup(u32 key) {
        if (first() == 0) return 0;
        u32 i = find(used.count, key);
        return i < used.count ? at(i) : 0;
    }
    cache_entry* next_same(cache_entry* e) { u32 i = e->at; if (i < used.count - 1) { cache_entry* n = entry(indices()[e->at + 1]); if (n->key == e->key) return n; } return 0; }
    struct named_object* get(u32 key) {
        cache_entry* e = lookup(key);
        return e != 0 ? e->value : 0;
    }
};
struct type { char pad_0[66]; u16 flags; };
struct type_ref { type* t; };
struct named_object { type_ref* f_0; };
struct holder { char pad_0[12]; named_cache c; };
extern "C" named_object* fn_002010bc(holder* h, u32 key, u32 mask) {
    if (key == 0) return 0;
    cache_entry* e = h->c.lookup(key);
    while (e != 0) {
        cache_entry* n = h->c.next_same(e);
        named_object* o = e->value;
        if (o != 0 && (o->f_0->t->flags & mask) != 0) return o;
        e = n;
    }
    return 0;
}
