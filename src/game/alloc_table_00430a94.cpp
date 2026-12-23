/* Script command: makes room for as many records as its value says and
   clears them. */
#include "wkc2.h"

struct Value {
    int type, value;
};

struct Record {
    int a;
    int b;
    int count;
    int* list;
};

struct Manager {
    void* heap;
    int cur;
    int k;
    char pad_1[68];
    Record* recs;
};

extern Manager* g_00430a94_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
void* fn_0037a39c(void*, int);
void* fn_00031c3c(void*, u32, int, int);
void* fn_00bc2f30(void*, int, u32);
}

extern "C" {
int fn_00430a94(Value* args) {
    int x = fn_00041b4c(args++);
    int y = fn_00041b4c(args++);
    int count = fn_00041b4c(args);
    Record* r = &g_00430a94_0->recs[g_00430a94_0->cur];
    r->a = x;
    r->b = y;
    r->count = count;
    if (count == 0) {
        r->list = 0;
        return 0;
    }
    void* heap_ptr = fn_0037a39c(g_00430a94_0->heap, 0);
    int* p = (int*)fn_00031c3c(heap_ptr, count * 4, 16, 0);
    if (!p) {
        return 0;
    }
    fn_00bc2f30(p, 0, count * 4);
    r->list = p;
    g_00430a94_0->k = 0;
    return 1;
}
}
