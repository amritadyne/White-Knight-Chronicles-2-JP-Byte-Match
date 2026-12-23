/* Script command: makes room for as many records as its value says and
   clears them. */
#include "wkc2.h"

struct Value {
    int type, value;
};

struct Record {
    char b[32];
};

struct Manager {
    int state;
    char pad_1[68];
    void* heap;
    int pad[3];
    Record* list;
    int count;
    int cur;
};

extern Manager* g_004adcb0_0;

extern "C" {
int fn_00041b4c(Value*);
void* fn_0037a39c(void*, int);
void* fn_00031c3c(void*, u32, int, int);
void* fn_00bc2f30(void*, int, u32);
}

extern "C" {
int fn_004adcb0(Value* args) {
    if (!g_004adcb0_0->heap) {
        return 0;
    }
    void* heap_ptr = fn_0037a39c(g_004adcb0_0->heap, 0);
    int count = fn_00041b4c(args);
    g_004adcb0_0->list = (Record*)fn_00031c3c(heap_ptr, count * sizeof(Record), 16, 0);
    g_004adcb0_0->count = 0;
    g_004adcb0_0->cur = 0;
    if (g_004adcb0_0->list) {
        fn_00bc2f30(g_004adcb0_0->list, 0, count * sizeof(Record));
        g_004adcb0_0->count = count;
    }
    g_004adcb0_0->state = 6;
    return 1;
}
}
