#include "wkc2.h"

struct mem_group { char p[100]; void* block; char q[24]; int kind; };

struct cache;
typedef u32 resource_ref;
extern "C" {
int fn_00c097ec(cache* s, u32 key, resource_ref* v);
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

static inline u32 max_(u32 a, u32 b);
static inline const u32& maxr(const u32& a, const u32& b);
static inline u32 maxv(const u32& a, const u32& b);
static inline int maxi(int a, int b);
static inline u32 maxf(u32 a, u32 b);
static inline u32 maxp(u32 a, const u32& b);
struct cache_entry {
    resource_ref value;
    u32 key;
    u16 next;
    u16 at;
    void set(u32 k, resource_ref v) { key = k; value = v; }
    void set2(u32 k, resource_ref v) { value = v; key = k; }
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
    void release() {
            if (block != 0) {
                cache_entry* base = block->base;
                for (u32 i = 0; i < size; i++) reset(base++);
                { if (block->base != 0) fn_0002b8ec(mem_pool(group), block->base, bytes(size) & ~1); };
                block = 0;
            }
    }
    __attribute__((always_inline)) int init(int id, u32 n, resource_ref value, bool grow) {
        group = id;
        grows = grow;
        none = value;
        if (n == 0) {
            release();
            table = 0;
            free.clear();
            used.clear();
            size = 0;
            return 1;
        }
        u32 at = n * sizeof(cache_entry);
        u32 bytes = at + n * sizeof(u16);
        u32 all = bytes;
        if (fn_0002b45c(id)->kind == 1) all += 8;
        void* m = fn_0002b9a0(mem_pool(id), all, 0);
        if (m == 0) return 0;
        table = at;
        size = n;
        fn_00bc2f30(m, 0, all);
        block = (cache_block*)fn_0002b45c(id)->block;
        if (block == 0) {
            block = (cache_block*)((char*)m + bytes);
            block->base = (cache_entry*)m;
            block->f_4 = 0;
        }
        cache_entry* first = block->base;
        cache_entry* e = first;
        for (u32 i = 0; (int)i < size - 1; i++) { reset(e); e++; (e - 1)->next = index(e); }
        reset(e);
        u16 a = index(first);
        u16 z = index(e);
        free.first = a;
        free.count = n;
        free.last = z;
        used.clear();
        return 1;
    }
    int resize(u32 n) { return init(group, n, none, grows); }
    void grow(u32 n) {
        u16 old = size;
        if (n < this->n()) n = this->n();
        cache_entry* base = block != 0 ? block->base : 0;
        u16 first = used.first;
        if (!resize(n)) return;
        if (n == 0) return;
        cache_entry* e = entry_of(base, first); while (e != 0) { fn_00c097ec(this, e->key, &e->value); e->value = none; if (e->next == 0) break; e = &base[e->next - 1]; }
        if (base != 0) fn_0002b8ec(mem_pool(group), base, bytes(old) & ~1);
    }
    void reserve3(u32 n) { u32 m = n; if (used.count > m) m = used.count; grow(m); }
    int reserve(u32 n) { grow(n); return size >= 90; }
    int reserve2(u32 n) { if (size >= n) return 1; grow(max_(n, used.count)); return size >= n; }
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
    static u32 find(cache_entry* base, u16* t, const u32& count, u32 key, u32* at) {
        u32 lo = 0; u32 hi = count - 1; int mid = 0;
        while (lo <= hi) {
            { u32 half = (hi - lo) >> 1; mid = lo + half; }
            cache_entry* e = entry_of(base, t[mid]);
            if (e->key == key) {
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
        *at = mid;
        return 0xffff;
    }
    static u32 upper(cache_entry* base, u16* t, u32 count, u32 key) { u32 pos = 0; u32 at = find(base, t, count, key, &pos); if (at < count) { pos = at + 1; while (count > pos) { if (entry_of(base, t[pos])->key != key) break; pos++; } } return pos; }
    const u16& n() const { return used.count; }
    void insert_index(cache_entry* e) { u16* t = indices(); u32 ta = (u32)t; u32 key = e->key; u32 m = n(); u32 pos = 0; if (m != 0) { pos = upper(block->base, t, m, key); if (n() > pos && key >= entry(t[pos])->key) pos++; } if (m >= pos) { t = (u16*)(ta + pos * 2); fn_00bc2ef0(t + 1, t, (m - pos) * sizeof(u16)); *t = index(e); for (u16 i = pos; i <= m; i++, t++) { cache_entry* x = entry(*t); if (x != 0) x->at = i; } } }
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
        u16 count = used.count;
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


extern "C" { void fn_000430e4(void*); void fn_00042dd8(void*, void*, s64); void fn_00041c84(void*, void*); void fn_00042d9c(void*); extern char g_01421cb4[]; }
struct reader { u64 p[3776 / 8]; reader() { fn_000430e4(this); } ~reader() { fn_00042d9c(this); } };
struct reader_ctx { char p[1192]; cache* target; };
extern reader_ctx g_014dc628;
static inline u32 max_(u32 a, u32 b) { return a < b ? b : a; }
static inline const u32& maxr(const u32& a, const u32& b) { return a < b ? b : a; }
static inline u32 maxv(const u32& a, const u32& b) { return a < b ? b : a; }
static inline int maxi(int a, int b) { return a < b ? b : a; }
static inline u32 maxf(u32 a, u32 b) { if (a < b) a = b; return a; }
static inline u32 maxp(u32 a, const u32& b) { u32 r = b; if (a > r) r = a; return r; }
static inline int fn_res(cache* s, u32 n) { s->grow(n); return s->size; }
extern "C" int fn_0022fb8c(cache* s, void* data, int n) {
    if (s->size < 90) { int m = 90; if (s->used.count > (u32)m) m = s->used.count; s->grow(m); if (s->size < 90) return 0; }
    g_014dc628.target = s;
    { reader p; fn_00042dd8(&p, data, n); fn_00041c84(&p, g_01421cb4); }
    g_014dc628.target = 0;
    return 1;
}
