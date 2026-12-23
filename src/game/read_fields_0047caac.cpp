/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

extern "C" void* fn_0037a3c4(void*, int);

extern "C" float fn_00041b94(Value*);
struct Sub {
    int z[2];
    int a;
    float b;
    char pad_1[28];
};

struct Record {
    char pad_2[12];
    int ok;
    char pad_3[40];
    Sub* list;
    char pad_4[68];
};

struct Manager {
    int k;
    char pad_5[228];
    void* heap;
    int count;
    int cur;
    Record* recs;
};

extern Manager* g_0047caac_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
float fn_00041b94(Value*);
void* fn_0037a39c(void*, int);
}

extern "C" {
int fn_0047caac(Value* args) {
    if (!g_0047caac_0->heap) {
        return 0;
    }
    if (!g_0047caac_0->recs) {
        return 0;
    }
    if (!g_0047caac_0->count) {
        return 0;
    }
    if (!fn_0037a39c(g_0047caac_0->heap, 0)) {
        return 0;
    }
    if (!fn_0037a3c4(g_0047caac_0->heap, 1)) {
        return 0;
    }
    if (!g_0047caac_0->recs[g_0047caac_0->cur - 1].ok) {
        return 0;
    }
    Sub* r = &g_0047caac_0->recs[g_0047caac_0->cur - 1].list[g_0047caac_0->k - 1];
    int x = fn_00041b4c(args++);
    float y = fn_00041b94(args);
    r->a = x;
    r->b = y;
    return 1;
}
}
