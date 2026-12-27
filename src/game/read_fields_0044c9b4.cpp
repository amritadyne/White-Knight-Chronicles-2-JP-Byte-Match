/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

union Any {
    int i;
    char c[4];
};

struct Record {
    char pad_1[12];
    Any a;
    int b;
    int c;
    int d;
    int g;
    int heap_ptr;
    int e;
    int f;
    char pad_2[20];
    int k;
    char pad_3[12];
};

struct Manager {
    char pad_4[8];
    u8 mode;
    char pad_5[8];
    int n1;
    Record* r1;
    char pad_6[8];
    int n2;
    Record* r2;
};

extern Manager* g_0044c9b4_0;
static inline Record* cur() {
    return g_0044c9b4_0->mode ? &g_0044c9b4_0->r2[g_0044c9b4_0->n2] : &g_0044c9b4_0->r1[g_0044c9b4_0->n1];
}
extern Manager* g_0044c9b4_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
bool fn_0044c9b4(Value* args) {
    Record* r;
    if (g_0044c9b4_0->mode) {
        r = &g_0044c9b4_0->r2[g_0044c9b4_0->n2];
    } else {
        r = &g_0044c9b4_0->r1[g_0044c9b4_0->n1];
    }
    r->a.i = 0;
    r->b = 0;
    r->c = 0;
    r->d = 0;
    r->e = 0;
    r->f = 0;
    r->g = 0;
    r->heap_ptr = 0;
    r->k = 0;
    r->a.i = fn_00041b4c(args);
    return 1;
}
}
