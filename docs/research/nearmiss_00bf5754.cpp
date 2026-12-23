// Near miss of 00bf5754: only the operand order of the test before the insertion differs: it follows SSA version numbers (6 copies: 00bf63b0 00bf7c54 00bf92e0 00bf9f3c 00bfb5c8)
#include "wkc2.h"

struct mem_counts { u32 f_0; u32 count; };
struct mem_object { u32 f_0; mem_counts* counts; u8 flags; };
struct mem_group { char p[100]; void* block; char q[24]; int kind; };

struct cache;
struct resource_ref;
extern "C" {
int fn_00bf5274(cache* s, int group, u32 n, const resource_ref& none, bool grows);
int fn_00bf5754(cache* s, u32 key, resource_ref* v);
int fn_00be89ac(const void* r);
void fn_00bf2ab8(void* r);
void fn_00032e9c(mem_object* o);
void fn_00032f00(mem_object* o);
mem_group* fn_0002b45c(int id);
struct mem_pool;
void fn_0002b48c(mem_pool* p, int id);
}
struct mem_pool { u32 a, b, c; mem_pool(int id) { fn_0002b48c(this, id); } };
extern "C" {
void fn_0002b8ec(mem_pool p, void* at, u32 size);
void* fn_0002b9a0(mem_pool p, u32 size, void* at);
void* fn_00bc2f30(void* p, int c, u32 n);
void* fn_00bc2ef0(void* d, const void* s, u32 n);
}

struct resource { mem_object* object; };

struct resource_ref {
    resource* p;
    void release() { if (p != 0) { fn_00032f00(p->object); p = 0; } }
    void addref() { if (p != 0) fn_00032e9c(p->object); }
    resource_ref() : p(0) {}
    resource_ref(const resource_ref& o) : p(o.p) { addref(); }
    ~resource_ref() { release(); }
    resource_ref& operator=(const resource_ref& o) {
        if (this != &o) { release(); p = o.p; addref(); }
        return *this;
    }
};

struct cache_entry {
    resource_ref value;
    u32 key;
    u16 next;
    u16 at;
    void reset(const resource_ref& none) { key = 0; value = none; next = 0; at = 0; }
};

struct cache_block { cache_entry* base; u32 f_4; };

struct cache_list { u16 first, last, count; void clear() { __builtin_memset(this, 0, 6); } };

struct cache {
    cache_list used;
    cache_list free;
    cache_block* block;
    u32 table;
    u8 group;
    bool grows;
    u16 size;
    resource_ref none;

    static cache_entry* entry_of(cache_entry* base, u16 i) { return i != 0 ? &base[i - 1] : 0; }
    void grow(u32 n) {
        u16 old = size;
        if (n < used.count) n = used.count;
        cache_entry* base = block != 0 ? block->base : 0;
        u16 first = used.first;
        if (!(u8)fn_00bf5274(this, group, n, resource_ref(none), grows)) return;
        if (n == 0) return;
        cache_entry* e = entry_of(base, first); while (e != 0) { fn_00bf5754(this, e->key, &e->value); e->value = none; if (e->next == 0) break; e = &base[e->next - 1]; }
        if (base != 0) fn_0002b8ec(mem_pool(group), base, bytes(old) & ~1);
    }
    cache_entry* pop() {
        cache_entry* e = entry(free.first);
        if (e == 0) return 0;
        if (free.last == free.first) { free.first = 0; free.last = 0; }
        else free.first = index(entry(e->next));
        free.count--;
        return e;
    }
    void push_used(cache_entry* e) {
        cache_entry* l = entry(used.last);
        u32 i = index(e);
        if (l != 0) l->next = i; else used.first = i;
        used.last = i;
    }
    static u32 find(cache_entry* base, u16* t, u32 count, u32 key, u32& at) {
        u32 hi = count - 1;
        u32 lo = 0;
        int mid = 0;
        while (lo <= hi) {
            mid = lo + ((hi - lo) >> 1);
            cache_entry* e = entry_of(base, t[mid]);
            if (key == e->key) {
                while (mid > 0 && entry_of(base, t[mid - 1])->key == key) mid--;
                return mid;
            }
            if (e->key > key) {
                if (mid <= 0) break;
                hi = mid - 1;
            } else {
                lo = mid + 1;
            }
        }
        at = mid;
        return 0xffff;
    }
    struct span { u32 at, pos; };
    static void upper(cache_entry* base, u32 key, u16* t, u32 count, u32& out) { span r; r.pos = 0; if (count != 0) { r.at = find(base, t, count, key, r.pos); if (r.at < count) { r.pos = r.at + 1; for (;;) { if (!(count > r.pos) || entry_of(base, t[r.pos])->key != key) break; r.at++; r.pos++; } } if (r.pos < count) { cache_entry* x = entry_of(base, t[r.pos]); if (x->key <= key) r.pos++; } { out = r.pos; return; } } { out = r.pos; return; } }
    void insert_index(cache_entry* e) { u32 pos; u32 key = e->key; cache_entry* base = block->base; u16 count = used.count; u16* t = indices(); upper(base, key, t, count, pos); u32 m = count; if (!(m >= pos)) return; t = t + pos; fn_00bc2ef0(t + 1, t, (m - pos) * sizeof(u16)); *t = index(e); for (u16 i = pos; i <= m; i++, t++) { cache_entry* x = entry(*t); if (x != 0) x->at = i; } }
    cache_entry* entry(u16 i) { return i != 0 ? &block->base[i - 1] : 0; }
    u32 index(cache_entry* e) { return e != 0 ? ((u32)e - (u32)block->base) / sizeof(cache_entry) + 1 : 0; }
    void reset(cache_entry* e) { e->key = 0; e->value = none; e->next = 0; e->at = 0; }
    static u32 bytes(int n) { return n * sizeof(cache_entry) + n * sizeof(u16); }
    void push_free(cache_entry* e) {
        cache_entry* l = entry(free.last); u32 i = index(e); if (l != 0) l->next = i; else free.first = i; free.last = i;
        free.count++;
    }
    void unlink(cache_entry* prev, cache_entry* e) {
        u32 i = index(e); if (prev != 0) prev->next = index(entry(e->next)); else used.first = e->next; if (used.last == i) used.last = index(prev);
        used.count--;
    }
    u16* indices() { return (u16*)((u32)block->base + table); }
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

static inline void pool_free(int id, void* p, u32 n) { fn_0002b8ec(mem_pool(id), p, n); }
static inline void* pool_alloc(int id, u32 n) { return fn_0002b9a0(mem_pool(id), n, 0); }
static inline void clear_all(cache_entry* p, const u16& n, const resource_ref& none) { for (u32 i = 0; i < n; i++) p[i].reset(none); }
static inline void clear_all2(cache_entry* p, const u16& n, const resource_ref& none) { cache_entry* e = p; for (u32 i = 0; i < n; i++, e++) e->reset(none); }
static inline void free_entries(cache* s) { if (s->block->base != 0) fn_0002b8ec(mem_pool(s->group), s->block->base, cache::bytes(s->size) & ~1); }

extern "C" int fn_00bf5754(cache* s, u32 key, resource_ref* v) {
    if (s->free.count == 0 && s->grows) s->grow(s->size + 1);
    cache_entry* e = s->pop();
    if (e == 0) return 0;
    e->key = key;
    e->value = *v;
    s->push_used(e);
    s->insert_index(e);
    s->used.count++;
    e->next = 0;
    return 1;
}
