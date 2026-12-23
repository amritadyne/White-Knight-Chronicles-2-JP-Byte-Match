/* Script command: makes room for as many records as its value says and
   clears them. */
#include "wkc2.h"

struct Value {
    int type, value;
};

struct Record {
    char b[12];
};

struct Manager {
    void* heap;
    char pad_1[40];
    Record* list;
    int count;
};

extern Manager* g_004995a8_0;

extern "C" {
int fn_00041b4c(Value*);
void* fn_0037a39c(void*, int);
void* fn_00031c3c(void*, u32, int, int);
void* fn_00bc2f30(void*, int, u32);
}

extern "C" {
int fn_004995a8(Value* args) {
    if (!g_004995a8_0->heap) {
        return 0;
    }
    void* heap_ptr = fn_0037a39c(g_004995a8_0->heap, 0);
    if (!heap_ptr) {
        return 0;
    }
    int count = fn_00041b4c(args);
    u32 size = count * sizeof(Record);
    if (size) {
        g_004995a8_0->list = (Record*)fn_00031c3c(heap_ptr, size, 16, 0);
        if (g_004995a8_0->list) {
            fn_00bc2f30(g_004995a8_0->list, 0, size);
        }
    } else {
        g_004995a8_0->list = 0;
    }
    g_004995a8_0->count = count;
    fn_00bc2f30(g_004995a8_0->list, 0, count * sizeof(Record));
    return 1;
}
}
