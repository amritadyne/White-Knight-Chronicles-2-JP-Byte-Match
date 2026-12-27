/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

struct Record {
    char pad_1[44];
    u8 a;
    u8 b;
    u8 c;
    char pad_2[33];
};

struct Manager {
    char pad_3[8];
    u8 mode;
    char pad_4[8];
    int n1;
    Record* r1;
    char pad_5[8];
    int n2;
    Record* r2;
};

extern Manager* g_0044c8fc_0;
static inline Record* cur() {
    return g_0044c8fc_0->mode ? &g_0044c8fc_0->r2[g_0044c8fc_0->n2] : &g_0044c8fc_0->r1[g_0044c8fc_0->n1];
}
extern Manager* g_0044c8fc_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
bool fn_0044c8fc(Value* args) {
    Record* r;
    if (g_0044c8fc_0->mode) {
        r = &g_0044c8fc_0->r2[g_0044c8fc_0->n2];
    } else {
        r = &g_0044c8fc_0->r1[g_0044c8fc_0->n1];
    }
    r->a = fn_00041b4c(args++);
    r->b = fn_00041b4c(args++);
    r->c = fn_00041b4c(args);
    return 1;
}
}
