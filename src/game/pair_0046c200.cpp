#include "wkc2.h"
/* Script command: makes room for as many records as its value says and
   clears them. */

struct Value {
    int type, value;
};

struct Record {
    char b[24];
};

struct Manager {
    void* heap;
    Record* list;
    int count;
    int cur;
};

extern Manager* g_0046c200_0;

extern "C" {
int fn_00041b4c(Value*);
void* fn_0037a39c(void*, int);
void* fn_00031c3c(void*, u32, int, int);
void* fn_00bc2f30(void*, int, u32);
}

extern "C" {
int fn_0046c200(Value* args) {
    void* heap_ptr = fn_0037a39c(g_0046c200_0->heap, 0);
    if (!heap_ptr) {
        return 0;
    }
    g_0046c200_0->count = fn_00041b4c(args);
    if (g_0046c200_0->count) {
        u32 size = g_0046c200_0->count * 28;
        g_0046c200_0->list = (Record*)fn_00031c3c(heap_ptr, size, 16, 0);
        fn_00bc2f30(g_0046c200_0->list, 0, size);
    }
    g_0046c200_0->cur = 0;
    return 1;
}
}

