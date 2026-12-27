/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

extern "C" void* fn_0037a3c4(void*, int);
struct Sub {
    int z[9];
    int a;
    int b;
};

struct Record {
    char pad_1[12];
    int ok;
    char pad_2[40];
    Sub* list;
    char pad_3[68];
};

struct Manager {
    int k;
    char pad_4[228];
    void* heap;
    int count;
    int cur;
    Record* recs;
};

extern Manager* g_004799e0_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
void* fn_0037a39c(void*, int);
}

extern "C" {
int fn_004799e0(Value* args) {
    if (!g_004799e0_0->heap) {
        return 0;
    }
    if (!g_004799e0_0->recs) {
        return 0;
    }
    if (!g_004799e0_0->count) {
        return 0;
    }
    if (!fn_0037a39c(g_004799e0_0->heap, 0)) {
        return 0;
    }
    if (!fn_0037a3c4(g_004799e0_0->heap, 1)) {
        return 0;
    }
    if (!g_004799e0_0->recs[g_004799e0_0->cur - 1].ok) {
        return 0;
    }
    Sub* r = &g_004799e0_0->recs[g_004799e0_0->cur - 1].list[g_004799e0_0->k - 1];
    u16 x = fn_00041b4c(args++);
    u16 y = fn_00041b4c(args);
    r->a = x;
    r->b = y;
    return 1;
}
}
