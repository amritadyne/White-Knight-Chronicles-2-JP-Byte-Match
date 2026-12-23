/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

extern "C" float fn_00041b94(Value*);
struct Sub {
    char pad_1[11];
    u8 a;
    float b;
};

struct Record {
    char pad_2[48];
    Sub* list;
    u16 count;
    u16 cur;
    char pad_3[24];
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

extern Manager* g_0044cd18_0;
static inline Record* cur() {
    return g_0044cd18_0->mode ? &g_0044cd18_0->r2[g_0044cd18_0->n2] : &g_0044cd18_0->r1[g_0044cd18_0->n1];
}
extern Manager* g_0044cd18_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
float fn_00041b94(Value*);
}

extern "C" {
bool fn_0044cd18(Value* args) {
    Record* r;
    if (g_0044cd18_0->mode) {
        r = &g_0044cd18_0->r2[g_0044cd18_0->n2];
    } else {
        r = &g_0044cd18_0->r1[g_0044cd18_0->n1];
    }
    if (r->list && r->count > r->cur) {
        r->list[r->cur].a = fn_00041b4c(args++);
        r->list[r->cur].b = fn_00041b94(args);
    }
    return 1;
}
}
