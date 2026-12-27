/* Script command: makes room for as many records as its value says and
   clears them. */
#include "wkc2.h"

struct Value {
    int type, value;
};

struct Sub {
    char b[28];
};

struct Record {
    int id;
    u16 count;
    char pad_1[2];
    Sub* list;
};

struct Manager {
    char pad_2[84];
    void* heap;
    Record* cur;
    u16 k;
};

struct Table_;

extern "C" int fn_000769b4(void*, char*, int, int, int, int);
struct Obj {
    int x;
};

extern Obj H_;
extern Manager* g_0046d154_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
void* fn_0037a39c(void*, int);
void* fn_00031c3c(void*, u32, int, int);
void* fn_00bc2f30(void*, int, u32);
}

extern "C" {
int fn_0046d154(Value* args) {
    g_0046d154_0->cur->id = fn_000769b4(&H_, fn_00041bd0(args++), 0, -1, 0, 0);
    g_0046d154_0->cur->count = fn_00041b4c(args);
    void* heap_ptr = fn_0037a39c(g_0046d154_0->heap, 0);
    if (!heap_ptr) {
        return 0;
    }
    if (g_0046d154_0->cur->count) {
        u32 size = g_0046d154_0->cur->count * sizeof(Sub);
        g_0046d154_0->cur->list = (Sub*)fn_00031c3c(heap_ptr, size, 16, 0);
        fn_00bc2f30(g_0046d154_0->cur->list, 0, size);
    }
    g_0046d154_0->k = 0;
    return 1;
}
}
