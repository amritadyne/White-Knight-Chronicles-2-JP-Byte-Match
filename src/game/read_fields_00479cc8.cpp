/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

extern "C" void* fn_0037a3c4(void*, int);
struct Sub {
    char pad_1[16];
    char* a;
    char* b;
    char* c;
    char pad_2[16];
};

struct Record {
    char pad_3[12];
    void* ok;
    char pad_4[40];
    Sub* list;
    char pad_5[68];
};

struct Manager {
    int k;
    char pad_6[228];
    void* heap;
    int count;
    int cur;
    Record* recs;
};

extern Manager* g_00479cc8_0;

extern "C" {
char* fn_00041bd0(Value*);
void* fn_0037a39c(void*, int);
}

extern "C" {
int fn_00479cc8(Value* args, int argc) {
    if (!g_00479cc8_0->heap) {
        return 0;
    }
    if (!g_00479cc8_0->recs) {
        return 0;
    }
    if (!g_00479cc8_0->count) {
        return 0;
    }
    if (!fn_0037a39c(g_00479cc8_0->heap, 0)) {
        return 0;
    }
    if (!fn_0037a3c4(g_00479cc8_0->heap, 1)) {
        return 0;
    }
    if (!g_00479cc8_0->recs[g_00479cc8_0->cur - 1].ok) {
        return 0;
    }
    Sub* r = &g_00479cc8_0->recs[g_00479cc8_0->cur - 1].list[g_00479cc8_0->k - 1];
    char* size = fn_00041bd0(args++);
    char* t = fn_00041bd0(args++);
    char* u = 0;
    if (argc == 3) {
        u = fn_00041bd0(args);
    }
    r->a = size;
    r->b = t;
    r->c = u;
    return 1;
}
}
