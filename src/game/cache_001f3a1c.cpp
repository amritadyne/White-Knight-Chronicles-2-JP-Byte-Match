// Lookup in a cache sorted by key (binary search over 16-bit entry numbers).
#include "wkc2.h"
// Stands in for the declarations of the original's headers: their number decides the order of some operands.
template <int N> struct header_decls : header_decls<N - 1> {};
template <> struct header_decls<0> {};
template struct header_decls<205>;
extern "C" void fn_00032e9c(void* o);
struct counted { void* object; u32 count; int add() { return ++count; } };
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
    u16* indices() { return (u16*)((u32)block->base + table); }
    u16* slot(u32 i) { return indices() + i; }
    cache_entry* at(u32 i) { return entry(*slot(i)); }
    u32 find(u32 count, u32 key) {
        if (count != 0) {
        u32 lo = 0; u32 hi = count - 1;
        
        while (lo <= hi) {
            int mid = lo + ((hi - lo) >> 1);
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
        }
        return 0xffff;
    }

    cache_entry* lookup(u32 key) { if (entry(used.first) == 0) return 0;u32 i = find(used.count, key);if (i < used.count) return *slot(i) != 0 ? &block->base[*slot(i) - 1] : 0; return 0; }
    handle get(u32 key) { cache_entry* e = lookup(key); if (e != 0) return e->value; return handle(); }
};
extern "C" { struct hasher; extern hasher g_hasher2; u32 fn_000769b4(hasher* h, const char* s, int seed, int n, int a, int b); }
static inline u32 hash(const char* s) { return fn_000769b4(&g_hasher2, s, 0, -1, 0, 0); }
struct owner { char pad_0[260]; handle_cache cache; };
extern "C" handle fn_001f3a1c(owner* s, const char* name) {
    cache_entry* e = s->cache.lookup(hash(name)); if (e != 0) return e->value; return handle();
}
