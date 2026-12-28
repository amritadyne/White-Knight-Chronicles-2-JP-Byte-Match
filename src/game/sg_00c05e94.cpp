#include "wkc2.h"
struct cache;
struct res_ { u32 f_0; int id; }; typedef res_* resource_ref;
struct own_ { char p[193]; u8 group; };
extern "C" {
struct mem_pool;
void fn_0002b48c(mem_pool* p, int id);
void* fn_00bc2ef0(void* d, const void* s, u32 n);
}
struct mem_pool { u32 a, b, c; mem_pool(int id) { fn_0002b48c(this, id); } };
extern "C" void fn_0002b8ec(mem_pool p, void* at, u32 size);
struct cache_entry {
    resource_ref value;
    u32 key;
    u16 next;
    u16 at;
};

struct cache_block {
    cache_entry* base;
    u32 f_4;
};

// Entries are named by their number, from 1; 0 is none.
struct cache_list {
    u16 first;
    u16 last;
    u16 count;
    void clear() { __builtin_memset(this, 0, 6); }
};

struct cache {
    cache_list used;
    cache_list free;
    cache_block* block;
    u32 table;
    u8 group;
    bool grows;
    u16 size;
    resource_ref none;

    static u32 bytes(int n) { return n * sizeof(cache_entry) + n * sizeof(u16); }
    cache_entry* entry(u16 i) { return i != 0 ? &block->base[i - 1] : 0; }
    u32 index(cache_entry* e) { return e != 0 ? ((u32)e - (u32)block->base) / sizeof(cache_entry) + 1 : 0; }
    u16* indices() { return (u16*)((u32)block->base + table); }

    void reset(cache_entry* e) {
        e->key = 0;
        e->value = none;
        e->next = 0;
        e->at = 0;
    }

    void free_entries() {
        if (block->base != 0) fn_0002b8ec(mem_pool(group), block->base, bytes(size) & ~1);
    }

    u32 index_1(cache_entry* e) { return index(e); }
    u32 index_2(cache_entry* e) { return index_1(e); }
    u32 index_3(cache_entry* e) { return index_2(e); }
    cache_entry* entry_1(u16 i) { return entry(i); }
    cache_entry* entry_2(u16 i) { return entry_1(i); }
    cache_entry* entry_3(u16 i) { return entry_2(i); }
    void push_free_1(cache_entry* e) { push_free(e); }
    void push_free_2(cache_entry* e) { push_free_1(e); }
    void push_free_3(cache_entry* e) { push_free_2(e); }
    void reset_1(cache_entry* e) { reset(e); }
    void reset_2(cache_entry* e) { reset_1(e); }
    void unlink_1(cache_entry* p, cache_entry* e) { unlink(p, e); }
    resource_ref remove(cache_entry* prev, cache_entry* e) { drop_index(e->at); return take(prev, e); }
    void push_free(cache_entry* e) {
        cache_entry* l = entry(free.last);
        u32 i = index(e);
        if (l != 0) l->next = i;
        else free.first = i;
        free.last = i;
        free.count++;
    }

    void unlink(cache_entry* prev, cache_entry* e) {
        u32 i = index(e);
        if (prev != 0) prev->next = index(entry(e->next));
        else used.first = e->next;
        if (used.last == i) used.last = index(prev);
        used.count--;
    }

    void drop_index(u32 at) {
        u32 count = used.count;
        if (at < count) {
            u16* t = indices() + at;
            int n = count - at - 1;
            if (n != 0) fn_00bc2ef0(t, t + 1, n * 2);
            *(u16*)((u32)t + n * 2) = 0;
            for (u16 i = at; i < count - 1; i++, t++) {
                cache_entry* e = entry(*t);
                if (e != 0) e->at = i;
            }
        }
    }

    resource_ref take(cache_entry* prev, cache_entry* e) {
        unlink(prev, e);
        resource_ref v(e->value);
        reset(e);
        push_free(e);
        reset(e);
        return v;
    }

};
extern "C" void fn_00c05a54(res_* p, mem_pool m, void* q);
extern "C" void fn_00c05e94(own_* o, int id, cache* s, cache_entry* e) {
    cache_entry* prev = 0;
    while (e != 0) { cache_entry* next = s->entry(e->next); if (e->value->id == id) { resource_ref r = e->value; s->drop_index(e->at); s->take(prev, e); fn_00c05a54(r, mem_pool(o->group), r); } else { prev = e; } e = next; }
}
