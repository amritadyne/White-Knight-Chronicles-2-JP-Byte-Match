/* Script command: makes room for as many records as its value says and
   clears them. */
#include "wkc2.h"

struct Value {
    int type, value;
};

struct Record {
    char b[52];
};

struct Manager {
    char pad_1[32];
    void* heap;
    Record* list;
    int count;
    int cur;
    int pad_2[5];
    int state;
};

extern Manager* g_0048c5f0_0;

extern "C" {
int fn_00041b4c(Value*);
void* fn_0037a39c(void*, int);
void* fn_00031c3c(void*, u32, int, int);
void* fn_00bc2f30(void*, int, u32);
}

extern "C" {
static __attribute__((noinline)) void* stub_0048ba60(Manager* m) {
    asm("");
    return (void*)1;
}
int fn_0048c5f0(Value* args) {
    g_0048c5f0_0->state = 3;
    bool ret = false;
    if (g_0048c5f0_0->heap) {
        void* heap_ptr = fn_0037a39c(stub_0048ba60(g_0048c5f0_0), 0);
        int count = fn_00041b4c(args);
        u32 size = count * sizeof(Record);
        if (size) {
            g_0048c5f0_0->list = (Record*)fn_00031c3c(heap_ptr, size, 16, 0);
            if (g_0048c5f0_0->list) {
                fn_00bc2f30(g_0048c5f0_0->list, 0, size);
            }
        } else {
            g_0048c5f0_0->list = 0;
        }
        g_0048c5f0_0->count = count;
        g_0048c5f0_0->cur = 0;
        ret = true;
    }
    return ret;
}
}
