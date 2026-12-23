/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

struct It {
    char pad_1[8];
    u8 a, b, c;
    char pad_2[5];
};

struct Record {
    char pad_3[48];
    It* list;
    u16 count;
    u16 cur;
    char pad_4[24];
};

struct Manager {
    char pad_5[8];
    bool mode;
    char pad_6[11];
    int i1;
    Record* r1;
    char pad_7[8];
    int i2;
    Record* r2;
};

extern Manager* g_0044c7c0_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
bool fn_0044c7c0(Value* args) {
    Record* r;
    if (g_0044c7c0_0->mode) {
        r = &g_0044c7c0_0->r2[g_0044c7c0_0->i2];
    } else {
        r = &g_0044c7c0_0->r1[g_0044c7c0_0->i1];
    }
    if (!r->list) {
        return 1;
    }
    if (r->cur >= r->count) {
        return 1;
    }
    r->list[r->cur].a = fn_00041b4c(args++);
    r->list[r->cur].b = fn_00041b4c(args++);
    r->list[r->cur].c = fn_00041b4c(args++);
    return 1;
}
}
