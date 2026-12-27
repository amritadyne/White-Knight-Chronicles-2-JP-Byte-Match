/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

extern "C" void* fn_0037a3c4(void*, int);
struct Record {
    u16 a;
    char pad_1[2];
    char* b;
    int c;
    int d;
    char pad_2[24];
};

struct Manager {
    char pad_3[112];
    void* heap;
    int count;
    int cur;
    Record* recs;
};

extern Manager* g_0047adf4_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
int fn_0047adf4(Value* args) {
    if (!g_0047adf4_0->heap) {
        return 0;
    }
    if (!g_0047adf4_0->recs) {
        return 0;
    }
    if (!g_0047adf4_0->count) {
        return 0;
    }
    if (!fn_0037a3c4(g_0047adf4_0->heap, 1)) {
        return 0;
    }
    int x = fn_00041b4c(args++);
    char* y = fn_00041bd0(args++);
    int z = fn_00041b4c(args++);
    int w = fn_00041b4c(args);
    Record* r = &g_0047adf4_0->recs[g_0047adf4_0->cur];
    r->a = x;
    r->b = y;
    r->c = z;
    r->d = w;
    return 1;
}
}
