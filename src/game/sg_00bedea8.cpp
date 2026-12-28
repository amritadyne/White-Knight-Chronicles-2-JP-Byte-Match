#include "wkc2.h"
struct mem_group { char p[100]; void* block; char q[24]; int kind; };
struct cache;
struct u4 { u32 v; u4() {} u4(u32 x) { v = x; } } __attribute__((packed)); struct resource_ref { u4 a; u32 b; };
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
    void reset1(cache_entry* e) { reset(e); }
    void reset2(cache_entry* e) { reset1(e); }
    u16 index1(cache_entry* e) { return index(e); }
    u16 index2(cache_entry* e) { return index1(e); }
    u16 index3(cache_entry* e) { return index2(e); }
    void clear_n(cache_entry* p, u32 n) { cache_entry* e = p; for (u32 i = 0; i < n; i++, e++) { e->key = 0; e->value = none; e->next = 0; e->at = 0; } }
    void clear_u(cache_entry* p, const u16& n) { cache_entry* e = p; for (u32 i = 0; i < n; i++, e++) { e->key = 0; e->value = none; e->next = 0; e->at = 0; } }
    void clear_r(cache_entry* e, const u16& n) { for (u32 i = 0; i < n; i++, e++) { e->key = 0; e->value = none; e->next = 0; e->at = 0; } }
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
        cache_entry* first = block->base; cache_entry* e = first; for (u32 i = 0; (int)i < size - 1; i++) { reset(e); e++; (e - 1)->next = index3(e); } reset(e);
        free.first = index3(first); free.count = n; free.last = index3(e);
        used.clear();
        return 1;
    }
};
extern "C" int fn_00bedea8(cache* s, int id, u32 n, resource_ref value, bool grow) { return s->init(id, n, value, grow); }
