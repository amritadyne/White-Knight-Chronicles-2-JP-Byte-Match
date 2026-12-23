import itertools
H='''#include "wkc2.h"
struct counted { int count; };
struct handle {
    counted* p;
    handle() : p(0) {}
    handle(const handle& o) : p(o.p) { if (p != 0) { p->count++; @T@ } }
};
struct cache_entry { handle value; u32 key; u16 next, at; };
struct cache_block { cache_entry* base; u32 f_4; };
struct cache_list { u16 first, last, count; };
struct handle_cache {
    cache_list used, free;
    cache_block* block;
    u32 table;
    cache_entry* entry(u16 i) { return i != 0 ? &block->base[i - 1] : 0; }
    static cache_entry* entry_of(cache_entry* base, u16 i) { return i != 0 ? &base[i - 1] : 0; }
    u16* indices() { return (u16*)((u32)block->base + table); }
    static u32 find(cache_entry* base, u16* t, u32 count, u32 key@AT@) {
        if (count != 0) {
        u32 hi = count - 1;
        u32 lo = 0;
        @M@
        while (lo <= hi) {
            @MM@ = lo + ((hi - lo) >> 1);
            cache_entry* e = entry_of(base, t[mid]);
            if (key == e->key) {
                while (mid > 0 && entry_of(base, t[mid - 1])->key == key) mid--;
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
    cache_entry* lookup(u32 key) {
        @L@
    }
};
struct owner { char pad_0[36]; handle_cache cache; handle get(u32 key); };
extern "C" handle fn_001f1c7c(owner* s, u32 key) {
    @G@
}
'''
L=['if (entry(used.first) == 0) return 0; u32 count = used.count; u32 i = find(block->base, indices(), count, key); if (i < count) return entry(indices()[i]); return 0;',
'if (entry(used.first) == 0) return 0; u32 i = find(block->base, indices(), used.count, key); if (i < used.count) return entry(indices()[i]); return 0;',
'if (entry(used.first) == 0) return 0; u32 i = find(block->base, indices(), used.count, key); if (i >= used.count) return 0; return entry(indices()[i]);',
'cache_entry* f = entry(used.first); if (f != 0) { u32 i = find(block->base, indices(), used.count, key); if (i < used.count) return entry(indices()[i]); } return 0;']
G=['cache_entry* e = s->cache.lookup(key); if (e != 0) return e->value; return handle();','cache_entry* e = s->cache.lookup(key); if (e == 0) return handle(); return e->value;','handle_cache& c = s->cache; cache_entry* e = c.lookup(key); if (e != 0) return handle(e->value); return handle();']
n=0
for l,g,m,t in itertools.product(L,G,(0,1,2),('','int c = p->count;')):
    M=['int mid = 0;','',''][m]; MM=['mid','int mid','u32 mid'][m]
    x=H.replace('@L@',l).replace('@G@',g).replace('@MM@',MM).replace('@M@',M).replace('@AT@','').replace('@T@',t)
    open(f'build/try/zr/001f1c7c_{n}.cpp','w').write(x); n+=1
