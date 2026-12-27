// Lookup in a cache sorted by key (binary search over 16-bit entry numbers).
#include "wkc2.h"

struct frame_info { float f_0; };
struct settings { u32 f_0, f_4; };
struct handle_id { u32 a, b; };
struct script_value { u32 type; u32 value; };
struct cache_entry { struct named_object* value; u32 key; u16 next, at; };
struct cache_block { cache_entry* base; u32 f_4; };
struct cache_list { u16 first, last, count; };
struct named_cache {
    cache_list used, free;
    cache_block* block;
    u32 table;
    u32 f_14, f_18;

    cache_entry* entry(u16 i) { return i != 0 ? block->base + i - 1 : 0; }
    cache_entry* first() { return entry(used.first); }
    u16* indices() { return (u16*)((u32)block->base + table); }
    cache_entry* at(u32 i) { return entry(indices()[i]); }
    u16* slot(u32 i) { return indices() + i; }
    u32 find(u32 count, const u32& key) {
        if (count != 0) { char* t = (char*)indices(); 
        u32 hi = count - 1; u32 lo = 0;
        int mid;
        while (hi >= lo) {
            int half = (hi - lo) >> 1; mid = half + lo;
            cache_entry* e = entry(((u16*)t)[mid]);
            if (e->key == key) {
                while (mid > 0) { u16 i = ((u16*)t)[mid - 1]; if (entry(i)->key != key) break; mid--; }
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
    cache_entry* lookup(u32 key) { if (first() == 0) return 0;u32 count = used.count;u32 i = find(count, key);if (i < count) return at(i); return 0; }
    named_object* get(u32 key) { cache_entry* e = lookup(key); if (e == 0) return 0; return e->value; }
};
struct holder { char pad_0[68]; named_cache c; };
extern "C" named_object* fn_00201534(holder* h, u32 key) { return h->c.get(key); }
