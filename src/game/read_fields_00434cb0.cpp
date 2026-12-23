/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

extern "C"

    extern "C" void*
    fn_00031c3c(void*, u32, int, int);
static inline void* get(void* heap_ptr, u32 size) {
    if (size == 0) {
        return 0;
    }
    return fn_00031c3c(heap_ptr, size, 16, 0);
}
struct It20 {
    char pad_1[20];
};

struct It {
    int a, b, c, d;
    u8 e;
    u8 f;
    void setf(int x) {
        f = x;
    }
};

struct Sub {
    char pad_2[48];
    void* q;
    u16 m;
    u16 j;
    u16 count;
    u16 k;
    int list;
    char pad_3[16];
};

struct Record {
    char pad_4[12];
    u16 count, k;
    Sub* list;
};

struct Manager {
    char pad_5[4];
    void* ok;
    char pad_6[4];
    int cur;
    Record* recs;
};

extern Manager* g_00434cb0_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
void* fn_0037a39c(void*, int);
void* fn_00031c3c(void*, u32, int, int);
void* fn_00bc2f30(void*, int, u32);
}

extern "C" {
int fn_00434cb0(Value* args) {
    Record* o = &g_00434cb0_0->recs[g_00434cb0_0->cur];
    if (!o->list) {
        return 0;
    }
    if (!o->count) {
        return 0;
    }
    Sub* r = &o->list[o->k];
    r->count = fn_00041b4c(args);
    r->list = 0;
    r->k = 0;
    void* heap_ptr = fn_0037a39c(g_00434cb0_0->ok, 0);
    if (!heap_ptr) {
        return 0;
    }
    if (!r->count) {
        return 1;
    }
    u32 size = r->count * sizeof(It20);
    if (size) {
        r->list = (__typeof__(r->list))fn_00031c3c(heap_ptr, size, 16, 0);
        if (!r->list) {
            return 0;
        }
        fn_00bc2f30((void*)r->list, 0, size);
    } else {
        r->list = 0;
    }
    return 1;
}
}
