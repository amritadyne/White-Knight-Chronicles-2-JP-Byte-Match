// flags: -O2
#include "wkc2.h"

struct mem_group_00c0463c { char p[100]; void* block; char q[24]; int kind; };

struct cache_00c0463c;
void operator delete(void* p) throw() __asm__("fn_01056574");
extern "C" { void fn_00bc3750(void* p); void fn_000f3500(void* heap, void* p, u32 size); }
struct RefBase { ~RefBase() {} };
struct RefArr { void* p; ~RefArr() { if (p) { fn_00bc3750(p); p = 0; } } };
struct RefItem { int k; RefArr a; };
static inline void ref_dec(volatile int* n) { --*n; }
static inline void ref_inc(volatile int* n) { ++*n; }
static inline int ref_get(volatile int* n) { return *n; }
template <int N> struct RefBlock : RefBase {
    int n;
    RefItem e[N];
    ~RefBlock() {}
    void operator delete(void* p) { fn_000f3500(0, p, 4 + 8 * N); }
    int release() { ref_dec(&n); return ref_get(&n); }
    void rel() { if (release() == 0) delete this; }
    void addref() { ref_inc(&n); ref_get(&n); }
};
template <int N> struct Ref {
    RefBlock<N>* p;
    void free() { if (p) { p->rel(); p = 0; } }
    Ref() { p = 0; }
    Ref(const Ref& o) { p = o.p; if (p) p->addref(); }
    ~Ref() { free(); }
    Ref& operator=(const Ref& o) {
        if (this != &o) { free(); p = o.p; if (p) p->addref(); }
        return *this;
    }
};
typedef Ref<1> resource_ref;
extern "C" bool fn_00bffb5c(cache_00c0463c* s, int id, u32 n, resource_ref value, bool grow);
extern "C" {
} int f_00c0463c(cache_00c0463c* s, u32 key, resource_ref* v); extern "C" {
mem_group_00c0463c* fn_0002b45c(int id);
struct mem_pool_00c0463c;
void fn_0002b48c(mem_pool_00c0463c* p, int id);
}
struct mem_pool_00c0463c { u32 a, b, c; mem_pool_00c0463c(int id) { fn_0002b48c(this, id); } };
extern "C" {
void fn_0002b8ec(mem_pool_00c0463c p, void* at, u32 size);
void* fn_0002b9a0(mem_pool_00c0463c p, u32 size, void* at);
void* fn_00bc2f30(void* p, int c, u32 n);
void* fn_00bc2ef0(void* d, const void* s, u32 n);
}

struct cache_entry_00c0463c {
    resource_ref value;
    u32 key;
    u16 next;
    u16 at;
    void set(u32 k, const resource_ref& v) { key = k; value = v; }
    void set2(u32 k, resource_ref v) { value = v; key = k; }
    void reset(const resource_ref& none) { key = 0; value = none; next = 0; at = 0; }
};

struct cache_block_00c0463c { cache_entry_00c0463c* base; u32 f_4; };

struct cache_list_00c0463c { u16 first, last, count; void clear() { __builtin_memset(this, 0, 6); } };

static inline void pool_free(int id, void* p, u32 n) { fn_0002b8ec(mem_pool_00c0463c(id), p, n); }
static inline void* pool_alloc(int id, u32 n) { return fn_0002b9a0(mem_pool_00c0463c(id), n, 0); }
struct cache_00c0463c {
    cache_list_00c0463c used;
    cache_list_00c0463c free;
    cache_block_00c0463c* block;
    u32 table;
    u8 group;
    bool grows;
    u16 size;
    resource_ref none;

    static cache_entry_00c0463c* entry_of(cache_entry_00c0463c* base, u16 i) { return i != 0 ? &base[i - 1] : 0; }
    void release() {
            if (block != 0) {
                cache_entry_00c0463c* base = block->base;
                for (u32 i = 0; i < size; i++) reset(base++);
                { if (block->base != 0) pool_free(group, block->base, bytes(size) & ~1); };
                block = 0;
            }
    }
    int init(int id, u32 n, resource_ref value, bool grow) {
        group = id; none = value; grows = grow;
        if (n == 0) {
            release();
            table = 0;
            free.clear();
            used.clear();
            size = 0;
            return 1;
        }
        u32 at = n * sizeof(cache_entry_00c0463c);
        u32 bytes = at + n * sizeof(u16);
        u32 all = bytes;
        if (fn_0002b45c(id)->kind == 1) all += 8;
        void* m = fn_0002b9a0(mem_pool_00c0463c(id), all, 0);
        if (m == 0) return 0;
        table = at;
        size = n;
        fn_00bc2f30(m, 0, all);
        block = (cache_block_00c0463c*)fn_0002b45c(id)->block;
        if (block == 0) {
            block = (cache_block_00c0463c*)((char*)m + bytes);
            block->base = (cache_entry_00c0463c*)m;
            block->f_4 = 0;
        }
        cache_entry_00c0463c* first = block->base;
        cache_entry_00c0463c* e = first;
        for (u32 i = 0; int(i) < int(size) - 1; ++i) { reset(e); e++; (e - 1)->next = index(e); }
        reset(e);
        free.first = index(first);
 free.last = index(e);
 free.count = n;
        used.clear();
        return 1;
    }
    int resize(u32 n) { return init(group, n, none, grows); }
    void grow(u32 n) {
        u16 old = size;
        if (n < used.count) n = used.count;
        cache_entry_00c0463c* base = block != 0 ? block->base : 0;
        u16 first = used.first;
        if (!fn_00bffb5c(this, group, n, none, grows)) return;
        if (n == 0) return;
        cache_entry_00c0463c* e = entry_of(base, first); while (e != 0) { f_00c0463c(this, e->key, &e->value); e->value = none; if (e->next == 0) break; e = &base[e->next - 1]; }
        if (base != 0) fn_0002b8ec(mem_pool_00c0463c(group), base, bytes(old) & ~1);
    }
    cache_entry_00c0463c* pop() {
        cache_entry_00c0463c* e = entry(free.first);
        if (e == 0) return 0;
        if (free.last == free.first) { free.first = 0; free.last = 0; }
        else free.first = index(entry(e->next));
        free.count--;
        return e;
    }
    void push_used(cache_entry_00c0463c* e) {
        cache_entry_00c0463c* l = entry(used.last);
        u32 i = index(e);
        if (l != 0) l->next = i; else used.first = i;
        used.last = i;
    }
    static u32 find(cache_entry_00c0463c* base, u16* t, const u32& count, u32 key, u32* at) {
        u32 lo = 0; u32 hi = count - 1; int mid = 0;
        while (lo <= hi) {
            { u32 half = (hi - lo) >> 1; mid = lo + half; }
            u16 n = t[mid]; cache_entry_00c0463c* e = 0; if (n != 0) e = &base[n - 1];
            u32 k = e->key; if (k == key) {
                while (mid > 0) { n = t[mid - 1]; if ((n != 0 ? &base[n - 1] : 0)->key != key) break; mid--; }
                return mid;
            }
            if (k > key) {
                if (mid <= 0) break;
                hi = mid - 1;
            } else {
                lo = mid + 1;
            }
        }
        *at = mid;
        return 0xffff;
    }
    static u32 upper(cache_entry_00c0463c* base, u16* t, u32 count, u32 key) { u32 pos = 0; u32 at = find(base, t, count, key, &pos); if (at < count) { pos = at + 1; while (count > pos) { if (entry_of(base, t[pos])->key != key) break; pos++; } } return pos; }
    const u16& n() const { return used.count; }
u32 ind() { return (u32)block->base + table; }
static bool le(u32 a, u32 b) { return a <= b; } static bool lr(const u32& a, const u32& b) { return a <= b; } static bool ge(u32 a, u32 b) { return a >= b; } static bool lt(u32 a, u32 b) { return a < b; }
void insert_index(cache_entry_00c0463c* e) { u16* t = indices(); u32 ta = (u32)t; u32 key = e->key; u32 m = used.count; int mi = m; u32 pos = 0; if (0 < m) { pos = upper(block->base, t, m, key); if (n() > pos && key >= entry(t[pos])->key) pos++; } if ((u32)m >= pos) { t = (u16*)(pos * 2 + ta); fn_00bc2ef0(t + 1, t, (m - pos) * sizeof(u16)); *t = index(e); for (u16 i = pos; (u32)i <= (u32)mi; i++, t++) { cache_entry_00c0463c* x = entry(*t); if (x != 0) x->at = i; } } }
    cache_entry_00c0463c* entry(u16 i) { return i != 0 ? &block->base[i - 1] : 0; }
    u32 index(cache_entry_00c0463c* e) { return e != 0 ? ((u32)e - (u32)block->base) / sizeof(cache_entry_00c0463c) + 1 : 0; }
    void reset(cache_entry_00c0463c* e) { e->key = 0; e->value = none; e->next = 0; e->at = 0; }
    static u32 bytes(int n) { return n * sizeof(cache_entry_00c0463c) + n * sizeof(u16); }
    void push_free(cache_entry_00c0463c* e) {
        cache_entry_00c0463c* l = entry(free.last); u32 i = index(e); if (l != 0) l->next = i; else free.first = i; free.last = i;
        free.count++;
    }
    void unlink(cache_entry_00c0463c* prev, cache_entry_00c0463c* e) {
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
                cache_entry_00c0463c* e = entry(*t);
                if (e != 0) e->at = i;
            }
        }
    }
    resource_ref take(cache_entry_00c0463c* prev, cache_entry_00c0463c* e) {
        unlink(prev, e);
        resource_ref v(e->value);
        reset(e);
        push_free(e);
        reset(e);
        return v;
    }
};

static inline void clear_all(cache_entry_00c0463c* p, const u16& n, const resource_ref& none) { for (u32 i = 0; i < n; i++) p[i].reset(none); }
static inline void clear_all2(cache_entry_00c0463c* p, const u16& n, const resource_ref& none) { cache_entry_00c0463c* e = p; for (u32 i = 0; i < n; i++, e++) e->reset(none); }
static inline void free_entries(cache_00c0463c* s) { if (s->block->base != 0) fn_0002b8ec(mem_pool_00c0463c(s->group), s->block->base, cache_00c0463c::bytes(s->size) & ~1); }

int f_00c0463c(cache_00c0463c* s, u32 key, resource_ref* v) {
    if (s->free.count == 0 && s->grows) s->grow(s->size + 1);
    cache_entry_00c0463c* e = s->pop();
    if (e == 0) return 0;
    e->key = key; e->value = *v;
    s->push_used(e);
    s->insert_index(e);
    s->used.count++;
    e->next = 0;
    return 1;
}
// as ._Z10f_00c0463cP14cache_00c0463cjP3RefILi1EE 00c0463c
