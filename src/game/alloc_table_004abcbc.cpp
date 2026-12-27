/* Script command: makes room for as many records as its value says and
   clears them. */
#include "wkc2.h"

struct Value {
    int type, value;
};

enum State { STATE_0, STATE_2 = 2 };

struct Record {
    char b[64];
};

struct Manager {
    int state;
    char pad_1[36];
    void* heap;
    Record* list;
    int count;
    int cur;
};

extern Manager* g_004abcbc_0;

extern "C" {
int fn_00041b4c(Value*);
void* fn_0037a39c(void*, int);
void* fn_00031c3c(void*, u32, int, int);
void* fn_00bc2f30(void*, int, u32);
}

extern "C" {
int fn_004abcbc(Value* args) {
    if (!g_004abcbc_0->heap) {
        return 0;
    }
    void* heap_ptr = fn_0037a39c(g_004abcbc_0->heap, 0);
    if (!heap_ptr) {
        return 0;
    }
    int count = fn_00041b4c(args);
    u32 size = count * sizeof(Record);
    if (size == 0) {
        g_004abcbc_0->list = 0;
    } else {
        g_004abcbc_0->list = (Record*)fn_00031c3c(heap_ptr, size, 16, 0);
        fn_00bc2f30(g_004abcbc_0->list, 0, size);
    }
    g_004abcbc_0->count = count;
    g_004abcbc_0->cur = 0;
    g_004abcbc_0->state = (State)2;
    return 1;
}
}
