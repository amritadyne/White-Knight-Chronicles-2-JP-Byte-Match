/* Script command: makes room for as many records as its value says and
   clears them. */
#include "wkc2.h"

struct Value {
    int type, value;
};

struct Record {
    char b[48];
};

struct Set {
    int a, b;
    int count;
    Record* list;
};

struct Manager {
    int state;
    void* heap;
    char pad_1[16];
    Set* set;
    Record* list;
};

extern Manager* g_0043e054_0;

extern "C" {
int fn_00041b4c(Value*);
void* fn_0037a39c(void*, int);
void* fn_00031c3c(void*, u32, int, int);
void* fn_00bc2f30(void*, int, u32);
}

extern "C" {
int fn_0043e054(Value* args) {
    Value* v = &args[1];
    if (!g_0043e054_0->set) {
        return 0;
    }
    Set* set = g_0043e054_0->set;
    set->a = fn_00041b4c(args);
    set->b = fn_00041b4c(v++);
    set->count = fn_00041b4c(v);
    void* heap_ptr = fn_0037a39c(g_0043e054_0->heap, 0);
    if (!heap_ptr) {
        return 0;
    }
    u32 size = set->count * sizeof(Record);
    set->list = (Record*)fn_00031c3c(heap_ptr, size, 16, 0);
    if (set->list) {
        fn_00bc2f30(set->list, 0, size);
    }
    g_0043e054_0->list = set->list;
    return 1;
}
}
