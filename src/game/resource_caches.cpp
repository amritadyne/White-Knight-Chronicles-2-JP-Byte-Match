// Caches of shared graphics resources: a pool of entries in two linked lists
// (used and free) followed by a table of the used ones ordered by key. One
// copy of each function for every kind of resource.
#include "wkc2.h"

struct mem_counts {
    u32 f_0;
    u32 count;
};

struct mem_object {
    u32 f_0;
    mem_counts* counts;
    u8 flags;
};

struct mem_group {
    char pad_0[100];
    void* block;
    char pad_68[24];
    int kind;
};

struct mem_pool;

extern "C" {
void fn_00032e9c(mem_object* o);
void fn_00032f00(mem_object* o);
mem_group* fn_0002b45c(int group);
void fn_0002b48c(mem_pool* pool, int group);
void* fn_00bc2f30(void* p, int c, u32 n);
void* fn_00bc2ef0(void* to, const void* from, u32 n);
int fn_00be89ac(const void* value);
int fn_00bf4460(const void* value);
int fn_00bf38b4(const void* value);
int fn_00bed1c8(const void* value);
int fn_00bf38d4(const void* value);
int fn_00bf3894(const void* value);
int fn_00be8408(const void* value);
void fn_00bf2ab8(void* value);
void fn_00bf45b0(void* value);
void fn_00bf4480(void* value);
void fn_00bf4564(void* value);
void fn_00bf4518(void* value);
void fn_00bf44cc(void* value);
void fn_00be8928(void* value);
}

struct mem_pool {
    u32 a, b, c;
    mem_pool(int group) { fn_0002b48c(this, group); }
};

extern "C" {
void fn_0002b8ec(mem_pool pool, void* p, u32 size);
void* fn_0002b9a0(mem_pool pool, u32 size, void* at);
}

struct resource {
    mem_object* object;
};

struct resource_ref {
    resource* p;

    resource_ref() : p(0) {}
    resource_ref(const resource_ref& o) : p(o.p) { addref(); }
    ~resource_ref() { release(); }
    void addref() {
        if (p != 0) fn_00032e9c(p->object);
    }
    void release() {
        if (p != 0) {
            fn_00032f00(p->object);
            p = 0;
        }
    }
    resource_ref& operator=(const resource_ref& o) {
        if (this != &o) {
            release();
            p = o.p;
            addref();
        }
        return *this;
    }
};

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

struct resource_cache {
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

    __attribute__((always_inline)) int init(int id, u32 n, const resource_ref& value, bool grow) {
        group = id;
        none = value;
        grows = grow;
        if (n == 0) {
            if (block != 0) {
                cache_entry* base = block->base;
                for (u32 i = 0; i < size; i++) reset(&base[i]);
                free_entries();
                block = 0;
            }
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
        for (int i = 0; i < size - 1; i++) {
            reset(e);
            e++;
            (e - 1)->next = index(e);
        }
        reset(e);
        u16 a = index(first);
        u16 z = index(e);
        free.first = a;
        free.count = n;
        free.last = z;
        used.clear();
        return 1;
    }

};

extern "C" {

int fn_00bf5274(resource_cache* s, int group, u32 n, const resource_ref& none, bool grows) {
    return s->init(group, n, none, grows);
}

int fn_00bf5ed0(resource_cache* s, int group, u32 n, const resource_ref& none, bool grows) {
    return s->init(group, n, none, grows);
}

int fn_00bf6b2c(resource_cache* s, int group, u32 n, const resource_ref& none, bool grows) {
    return s->init(group, n, none, grows);
}

int fn_00bf7774(resource_cache* s, int group, u32 n, const resource_ref& none, bool grows) {
    return s->init(group, n, none, grows);
}

int fn_00bf8e00(resource_cache* s, int group, u32 n, const resource_ref& none, bool grows) {
    return s->init(group, n, none, grows);
}

int fn_00bfb0e8(resource_cache* s, int group, u32 n, const resource_ref& none, bool grows) {
    return s->init(group, n, none, grows);
}

int fn_00bfc98c(resource_cache* s, int group, u32 n, const resource_ref& none, bool grows) {
    return s->init(group, n, none, grows);
}

void fn_00bf4844(resource_cache* s) {
    cache_entry* e = s->entry(s->used.first);
    cache_entry* prev = 0;
    while (e != 0) {
        cache_entry* next = s->entry(e->next);
        if ((u8)fn_00be89ac(&e->value) || ((e->value.p->object->flags & 1) && e->value.p->object->counts->count <= 1)) {
            fn_00bf2ab8(&e->value);
            s->drop_index(e->at);
            s->take(prev, e);
        } else {
            prev = e;
        }
        e = next;
    }
}

void fn_00bf4d5c(resource_cache* s) {
    cache_entry* e = s->entry(s->used.first);
    cache_entry* prev = 0;
    while (e != 0) {
        cache_entry* next = s->entry(e->next);
        if ((u8)fn_00bf4460(&e->value) || ((e->value.p->object->flags & 1) && e->value.p->object->counts->count <= 1)) {
            fn_00bf45b0(&e->value);
            s->drop_index(e->at);
            s->take(prev, e);
        } else {
            prev = e;
        }
        e = next;
    }
}

void fn_00bf83d0(resource_cache* s) {
    cache_entry* e = s->entry(s->used.first);
    cache_entry* prev = 0;
    while (e != 0) {
        cache_entry* next = s->entry(e->next);
        if ((u8)fn_00bf38b4(&e->value) || ((e->value.p->object->flags & 1) && e->value.p->object->counts->count <= 1)) {
            fn_00bf4480(&e->value);
            s->drop_index(e->at);
            s->take(prev, e);
        } else {
            prev = e;
        }
        e = next;
    }
}

void fn_00bf88e8(resource_cache* s) {
    cache_entry* e = s->entry(s->used.first);
    cache_entry* prev = 0;
    while (e != 0) {
        cache_entry* next = s->entry(e->next);
        if ((u8)fn_00bed1c8(&e->value) || ((e->value.p->object->flags & 1) && e->value.p->object->counts->count <= 1)) {
            fn_00bf4564(&e->value);
            s->drop_index(e->at);
            s->take(prev, e);
        } else {
            prev = e;
        }
        e = next;
    }
}

void fn_00bfa6b8(resource_cache* s) {
    cache_entry* e = s->entry(s->used.first);
    cache_entry* prev = 0;
    while (e != 0) {
        cache_entry* next = s->entry(e->next);
        if ((u8)fn_00bf38d4(&e->value) || ((e->value.p->object->flags & 1) && e->value.p->object->counts->count <= 1)) {
            fn_00bf4518(&e->value);
            s->drop_index(e->at);
            s->take(prev, e);
        } else {
            prev = e;
        }
        e = next;
    }
}

void fn_00bfabd0(resource_cache* s) {
    cache_entry* e = s->entry(s->used.first);
    cache_entry* prev = 0;
    while (e != 0) {
        cache_entry* next = s->entry(e->next);
        if ((u8)fn_00bf3894(&e->value) || ((e->value.p->object->flags & 1) && e->value.p->object->counts->count <= 1)) {
            fn_00bf44cc(&e->value);
            s->drop_index(e->at);
            s->take(prev, e);
        } else {
            prev = e;
        }
        e = next;
    }
}

void fn_00bfd5d4(resource_cache* s) {
    cache_entry* e = s->entry(s->used.first);
    cache_entry* prev = 0;
    while (e != 0) {
        cache_entry* next = s->entry(e->next);
        if ((u8)fn_00be8408(&e->value) || ((e->value.p->object->flags & 1) && e->value.p->object->counts->count <= 1)) {
            fn_00be8928(&e->value);
            s->drop_index(e->at);
            s->take(prev, e);
        } else {
            prev = e;
        }
        e = next;
    }
}

}
