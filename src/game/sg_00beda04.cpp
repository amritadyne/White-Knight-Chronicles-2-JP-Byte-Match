#include "wkc2.h"
struct mem_group { char p[100]; void* block; char q[24]; int kind; };
struct cache;
struct resource_ref { u32 a; void* b; void* c; u16 d; u16 e; u8 f; u32 g; u32 h; resource_ref() {} resource_ref(const resource_ref& o) { a = o.a; b = o.b; c = o.c; d = o.d; e = o.e; f = o.f; g = o.g; h = o.h; } resource_ref& operator=(const resource_ref& o) { a = o.a; b = o.b; c = o.c; d = o.d; e = o.e; f = o.f; g = o.g; h = o.h; return *this; } };
extern "C" {
mem_group* fn_0002b45c(int id);
struct mem_pool;
void fn_0002b48c(mem_pool* p, int id);
}
struct mem_pool { u32 a, b, c; mem_pool(int id) { fn_0002b48c(this, id); } };
extern "C" {
void fn_0002b8ec(mem_pool p, void* at, u32 size);
void* fn_0002b9a0(mem_pool p, u32 size, void* at);
void* fn_00bc2f30(void* p, int c, u32 n);
}
struct cache_entry {
    resource_ref value;
    u32 key;
    u16 next;
    u16 at;
    void wipe(const resource_ref& none) { key = 0; value = none; next = 0; at = 0; }
};
struct cache_block { cache_entry* base; u32 f_4; };
struct cache_list { u16 first, last, count; void clear() { __builtin_memset(this, 0, 6); } };
static inline void pool_free(int id, void* p, u32 n) { fn_0002b8ec(mem_pool(id), p, n); }
static inline void* pool_alloc(int id, u32 n) { return fn_0002b9a0(mem_pool(id), n, 0); }
struct cache {
    cache_list used;
    cache_list free;
    cache_block* block;
    u32 table;
    u8 group;
    bool grows;
    u16 size;
    resource_ref none;
    static u32 bytes(u32 n) { return n * sizeof(cache_entry) + n * sizeof(u16); }
    void reset(cache_entry* e) { e->wipe(none); }
    u16 index(cache_entry* e) { return e != 0 ? ((u32)e - (u32)block->base) / sizeof(cache_entry) + 1 : 0; }
    void free_block() { fn_0002b8ec(mem_pool(group), block->base, bytes(size) & ~1); }
    void free_(void* b, u16 n) { fn_0002b8ec(mem_pool(group), b, bytes(n) & ~1); }
    static void* alloc_(int id, u32 n) { return fn_0002b9a0(mem_pool(id), n, 0); }
    void clear() { cache_entry* base = block->base; for (u32 i = 0; i < size; i++) reset(base++); }
    void release() {
        if (block != 0) {
            cache_entry* base = block->base; for (u32 i = 0; i < size; i++) reset(base++);
            if (block->base != 0) fn_0002b8ec(mem_pool(group), block->base, bytes(size) & ~1);
            block = 0;
        }
    }
    int init(int id, u32 n, const resource_ref& value, bool grow) {
        group = id; none = value; grows = grow;
        if (n == 0) {
            release();
            table = 0;
            free.clear(); used.clear();
            size = 0;
            return 1;
        }
        u32 at = n * sizeof(cache_entry); u32 bytes = at + n * sizeof(u16); u32 all = bytes;
        if (fn_0002b45c(id)->kind == 1) all += 8;
        void* m = fn_0002b9a0(mem_pool(id), all, 0);
        if (m == 0) return 0;
        table = at; size = n;
        fn_00bc2f30(m, 0, all);
        block = (cache_block*)fn_0002b45c(id)->block;
        if (block == 0) {
            block = (cache_block*)((char*)m + bytes);
            block->base = (cache_entry*)m;
            block->f_4 = 0;
        }
        cache_entry* first = block->base; cache_entry* e = first; for (int i = 0; i < size - 1; i++) { reset(e); e->next = index(e + 1); e++; } reset(e);
        u16 a = index(first); u16 z = index(e); free.first = a; free.count = n; free.last = z;
        used.clear();
        return 1;
    }
};
extern "C" int fn_00beda04(cache* s, int id, u32 n, const resource_ref& value, bool grow) { return s->init(id, n, value, grow); }
