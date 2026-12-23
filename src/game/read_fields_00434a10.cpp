/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

extern "C" struct It {
    char pad_1[60];
};

struct Record {
    int a;
    It* list;
    u8 count;
};

struct Manager {
    u16 k;
    char pad_2[18];
    void* heap;
    int count;
    int cur;
    Record* recs;
};

extern Manager* g_00434a10_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
void* fn_0037a39c(void*, int);
void* fn_00031c3c(void*, u32, int, int);
void* fn_00bc2f30(void*, int, u32);
}
static inline void* get(void* heap_ptr, u32 size) {
    if (size == 0) {
        return 0;
    }
    return fn_00031c3c(heap_ptr, size, 16, 0);
}

extern "C" {
int fn_00434a10(Value* args) {
    if (!g_00434a10_0->recs) {
        return 0;
    }
    if (!g_00434a10_0->count) {
        return 0;
    }
    if (!g_00434a10_0->heap) {
        return 0;
    }
    void* heap_ptr = fn_0037a39c(g_00434a10_0->heap, 0);
    if (!heap_ptr) {
        return 0;
    }
    Record* r = &g_00434a10_0->recs[g_00434a10_0->cur];
    r->a = fn_00041b4c(args++);
    r->count = fn_00041b4c(args);
    if (r->count) {
        u32 size = r->count * sizeof(It);
        r->list = (It*)get(heap_ptr, size);
        if (size) {
            fn_00bc2f30(r->list, 0, size);
        }
    }
    g_00434a10_0->k = 0;
    return 1;
}
}
