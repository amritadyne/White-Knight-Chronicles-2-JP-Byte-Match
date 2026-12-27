/* Script command: makes room for as many records as its value says and
   clears them. */
#include "wkc2.h"

struct Value {
    int type, value;
};

struct Sub {
    char b[12];
};

struct Set {
    char pad_1[48];
    int count;
    Sub* list;
};

struct Manager {
    char pad_2[8];
    void* heap;
    Set* sets;
    char pad_3[4];
    int cur;
    int k;
};

extern "C" {
void* fn_00031c3c(void*, u32, int, int);
void* fn_00bc2f30(void*, int, u32);
}
static inline Sub* alloc_n(void* heap_ptr, int count) {
    u32 size = count * sizeof(Sub);
    Sub* p = (Sub*)fn_00031c3c(heap_ptr, size, 16, 0);
    if (p) {
        fn_00bc2f30(p, 0, size);
    }
    return p;
}
extern Manager* g_004a7c20_0;

extern "C" {
int fn_00041b4c(Value*);
void* fn_0037a39c(void*, int);
void* fn_00031c3c(void*, u32, int, int);
void* fn_00bc2f30(void*, int, u32);
}

extern "C" {
int fn_004a7c20(Value* args) {
    void* heap_ptr = fn_0037a39c(g_004a7c20_0->heap, 0);
    Set* set = &g_004a7c20_0->sets[g_004a7c20_0->cur];
    int count = fn_00041b4c(args);
    Sub* p = alloc_n(heap_ptr, count);
    if (!p) {
        return 0;
    }
    set->list = (Sub*)p;
    set->count = count;
    g_004a7c20_0->k = 0;
    return 1;
}
}
