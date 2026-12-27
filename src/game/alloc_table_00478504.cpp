/* Script command: makes room for as many records as its value says and
   clears them. */
#include "wkc2.h"

struct Value {
    int type, value;
};

struct Record {
    char b[16];
};

struct Manager {
    int state;
    char pad_1[148];
    void* heap;
    int count;
    char pad_2[4];
    Record* list;
};

extern Manager* g_00478504_0;

extern "C" {
int fn_00041b4c(Value*);
void* fn_0037a39c(void*, int);
void* fn_00031c3c(void*, u32, int, int);
void* fn_00bc2f30(void*, int, u32);
}

extern "C" {
int fn_00478504(Value* args) {
    if (!g_00478504_0->heap) {
        return 0;
    }
    void* heap_ptr = fn_0037a39c(g_00478504_0->heap, 0);
    if (!heap_ptr) {
        return 0;
    }
    int count = fn_00041b4c(args);
    if (count) {
        g_00478504_0->list = (Record*)fn_00031c3c(heap_ptr, count * sizeof(Record), 16, 0);
        g_00478504_0->count = count;
        fn_00bc2f30(g_00478504_0->list, 0, count * sizeof(Record));
    } else {
        g_00478504_0->list = 0;
        g_00478504_0->count = 0;
    }
    g_00478504_0->state = 0;
    return 1;
}
}
