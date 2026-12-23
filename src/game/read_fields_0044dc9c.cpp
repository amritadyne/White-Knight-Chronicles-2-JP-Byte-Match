/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

extern "C" struct It {
    char pad_1[20];
};

struct Record {
    char pad_2[56];
    u16 count;
    u16 k;
    int list;
    char pad_3[16];
};

struct Manager {
    char pad_4[8];
    bool mode;
    char pad_5[3];
    void* h1;
    char pad_6[4];
    int i1;
    Record* r1;
    void* h2;
    char pad_7[4];
    int i2;
    Record* r2;
};

extern Manager* g_0044dc9c_0;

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
int fn_0044dc9c(Value* args) {
    Record* r;
    if (g_0044dc9c_0->mode) {
        r = &g_0044dc9c_0->r2[g_0044dc9c_0->i2];
    } else {
        r = &g_0044dc9c_0->r1[g_0044dc9c_0->i1];
    }
    r->count = fn_00041b4c(args);
    r->list = 0;
    r->k = 0;
    void* heap_ptr;
    if (g_0044dc9c_0->mode) {
        heap_ptr = fn_0037a39c(g_0044dc9c_0->h2, 0);
    } else {
        heap_ptr = fn_0037a39c(g_0044dc9c_0->h1, 0);
    }
    if (!heap_ptr) {
        return 0;
    }
    if (!r->count) {
        return 1;
    }
    u32 size = r->count * sizeof(It);
    r->list = (__typeof__(r->list))get(heap_ptr, size);
    if (size) {
        fn_00bc2f30((void*)r->list, 0, size);
    }
    return 1;
}
}
