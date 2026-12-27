/* Script command: makes room for as many records as its value says and
   clears them. */
#include "wkc2.h"

struct Value {
    int type, value;
};

struct Record {
    char b[36];
};

struct Manager {
    char pad_1[16];
    void* heap;
    int count;
    int cur;
    Record* list;
    char pad_2[4122];
    u8 state;
};

extern Manager* g_0049f064_0;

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
static __attribute__((noinline)) void* stub_0049d4b4(Manager* m) {
    asm("");
    return (void*)1;
}
int fn_0049f064(Value* args) {
    g_0049f064_0->state = 4;
    if (!g_0049f064_0->heap) {
        return 0;
    }
    void* heap_ptr = fn_0037a39c(stub_0049d4b4(g_0049f064_0), 0);
    int count = fn_00041b4c(args);
    g_0049f064_0->count = count;
    g_0049f064_0->cur = 0;
    u32 size = count * sizeof(Record);
    g_0049f064_0->list = (Record*)get(heap_ptr, size);
    if (size) {
        fn_00bc2f30(g_0049f064_0->list, 0, size);
    }
    return 1;
}
}
