/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

struct Record {
    int a;
    int b;
    u16 c;
    u16 f;
    u16 e;
    char pad_1[2];
    int g;
    int d;
    char pad_2[4];
};

struct Manager {
    char pad_3[128];
    void* heap;
    int count;
    int cur;
    Record* recs;
};

extern Manager* g_004761dc_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
void* fn_0037a39c(void*, int);
}

extern "C" {
int fn_004761dc(Value* args) {
    if (!g_004761dc_0->heap) {
        return 0;
    }
    if (!g_004761dc_0->recs) {
        return 0;
    }
    if (!g_004761dc_0->count) {
        return 0;
    }
    if (!fn_0037a39c(g_004761dc_0->heap, 0)) {
        return 0;
    }
    int x = fn_00041b4c(args++);
    int y = fn_00041b4c(args++);
    int z = fn_00041b4c(args);
    Record* r = &g_004761dc_0->recs[g_004761dc_0->cur];
    r->a = x;
    r->b = y;
    r->c = z;
    r->f = 0;
    r->e = 0;
    r->g = 0;
    r->d = 0;
    return 1;
}
}
