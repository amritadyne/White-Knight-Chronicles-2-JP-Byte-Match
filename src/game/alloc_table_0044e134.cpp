/* Script command: makes room for as many records as its value says and
   clears them. */
#include "wkc2.h"

struct Value {
    int type, value;
};

struct Record {
    char b[80];
};

struct Manager {
    char pad_1[8];
    bool ready;
    char pad_2[19];
    void* heap;
    int count;
    int cur;
    Record* list;
};

extern Manager* g_0044e134_0;

extern "C" {
int fn_00041b4c(Value*);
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
int fn_0044e134(Value* args) {
    if (!g_0044e134_0->heap) {
        return 0;
    }
    g_0044e134_0->count = fn_00041b4c(args);
    g_0044e134_0->cur = 0;
    void* heap_ptr = fn_0037a39c(g_0044e134_0->heap, 0);
    if (!heap_ptr) {
        return 0;
    }
    if (g_0044e134_0->count) {
        u32 size = g_0044e134_0->count * sizeof(Record);
        g_0044e134_0->list = (Record*)get(heap_ptr, size);
        if (size) {
            fn_00bc2f30(g_0044e134_0->list, 0, size);
        }
    }
    g_0044e134_0->ready = 1;
    return 1;
}
}
