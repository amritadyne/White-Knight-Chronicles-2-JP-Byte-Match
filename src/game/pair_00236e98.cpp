#include "wkc2.h"
struct part { char p0[18]; u8 hide; char p19; float v[3]; float w[3]; float a; char p48[4]; };
struct cache_entry { u32 f0; u32 b0 : 8; u32 n : 8; u32 b1 : 11; u32 on : 1; int b2 : 4; part parts[4]; char p216[8]; u32 key; u16 next, at; };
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
            int mid = lo + ((hi - lo) / 2);
            cache_entry* e = entry(*(mid + indices()));
            if (key == e->key) {
                for (; mid > 0; mid--) if (entry(indices()[mid - 1])->key != key) break;
                return mid;
            }
            if (key < e->key) { if (mid <= 0) break; hi = mid - 1; } else { lo = mid + 1; }
        }
        }
        return 0xffff;
    }
    cache_entry* lookup(u32 key) { if (first() == 0) return 0; u32 count = used.count; u32 i = find(count, key); if (i >= count) return 0; return entry(indices()[i]); }
};
struct G { bool p0[20]; void* f20; }; extern G* g_014fae3c; extern "C" void fn_00bc5f80(void*, void*);
extern "C" void fn_00236e98(handle_cache* c, u16 key, float f) { void* o = g_014fae3c->f20; if (!o) return ; cache_entry* e = c->lookup(key); if (!e) return; for (u8 i = 0; i < e->n; i++) { e->parts[i].v[0] = f; e->parts[i].v[1] = f; e->parts[i].v[2] = f; } }
