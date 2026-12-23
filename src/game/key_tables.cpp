// Tables of keyed records, sorted by key when they are set up. The count may
// be left out: the table then ends at a record with key 0.
#include "wkc2.h"

struct key16 {
    u16 key;
    u16 value;
};

struct key32_16 {
    u32 key;
    u16 value;
};

struct key32_any {
    u32 key;
    union {
        u32 w;
        float f;
        u8 b[4];
    } value;
};

struct key32_64 {
    u32 key;
    u64 value;
};

struct key_table {
    void* records;
    u16 kind;
    u16 count;
    u32 f_8;
};

// a selection sort; returns the number of records
template <class R> static inline u32 sort_records(R* t, u32 n) {
    if (n <= 1) return n;
    R* a = t;
    for (u32 i = 0; i < n - 1;) {
        i++;
        R* b = a + 1;
        for (u32 j = i; j < n; j++, b++) {
            if (a->key > b->key) {
                R x = *a;
                *a = *b;
                *b = x;
            }
        }
        a++;
    }
    return n;
}

template <class R> static inline void set_records(key_table* s, R* t, u32 f_8, u32 n, u16 kind) {
    s->kind = kind;
    s->records = t;
    s->count = n;
    s->f_8 = f_8;
    if (!t) {
        n = 0;
    } else {
        if (n == 0) for (R* p = t; p->key; p++) n++;
        n = sort_records(t, n);
    }
    s->count = n;
}

extern "C" {

void fn_00076ff8(key_table* s, key16* t, u32 f_8, u32 n) { set_records(s, t, f_8, n, 0); }
void fn_00077104(key_table* s, key32_16* t, u32 f_8, u32 n) { set_records(s, t, f_8, n, 1); }
void fn_0007721c(key_table* s, key32_any* t, u32 f_8, u32 n) { set_records(s, t, f_8, n, 2); }
void fn_00077340(key_table* s, key32_64* t, u32 f_8, u32 n) { set_records(s, t, f_8, n, 3); }
void fn_000778a4(key_table* s, key16* t, u32 f_8, u32 n) { set_records(s, t, f_8, n, 0); }
void fn_000779b0(key_table* s, key32_16* t, u32 f_8, u32 n) { set_records(s, t, f_8, n, 1); }
void fn_00077ac8(key_table* s, key32_any* t, u32 f_8, u32 n) { set_records(s, t, f_8, n, 2); }
void fn_00077bec(key_table* s, key32_64* t, u32 f_8, u32 n) { set_records(s, t, f_8, n, 3); }

// a binary search by key; f_8 is the value of a key that isn't there
static inline u32 find_value(key_table* s, u32 key) {
    key16* t = (key16*)s->records;
    u32 r = s->f_8;
    int lo = 0;
    int hi = s->count - 1;
    while (lo <= hi) {
        int mid = lo + (hi - lo) / 2;
        key16* e = &t[mid];
        if (key == e->key) return e->value;
        if (key < e->key) {
            if (mid <= 0) break;
            hi = mid - 1;
        } else {
            lo = mid + 1;
        }
    }
    return r;
}

u32 fn_000775e0(u32 key, key_table* s) { return find_value(s, key); }

u64 fn_00076f3c(u32 key, key_table* s) {
    key32_64* t = (key32_64*)s->records;
    int lo = 0;
    int hi = s->count - 1;
    while (lo <= hi) {
        int mid = lo + (hi - lo) / 2;
        key32_64* e = &t[mid];
        if (key == e->key) return e->value;
        if (key < e->key) {
            if (mid <= 0) break;
            hi = mid - 1;
        } else {
            lo = mid + 1;
        }
    }
    return s->f_8;
}

}
