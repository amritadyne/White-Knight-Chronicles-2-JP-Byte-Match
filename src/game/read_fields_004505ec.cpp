/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

extern "C" int fn_0003f3ec(char*, char*);
struct Sub {
    char pad_1[4];
    int id;
    char pad_2[8];
};

struct Record {
    char pad_3[48];
    Sub* list;
    u16 count;
    u16 cur;
    char pad_4[24];
};

struct Manager {
    char pad_5[8];
    u8 mode;
    char pad_6[8];
    int n1;
    Record* r1;
    char pad_7[8];
    int n2;
    Record* r2;
};

extern Manager* g_004505ec_0;
static inline Record* cur() {
    return g_004505ec_0->mode ? &g_004505ec_0->r2[g_004505ec_0->n2] : &g_004505ec_0->r1[g_004505ec_0->n1];
}
extern Manager* g_004505ec_0;

extern "C" {
char* fn_00041bd0(Value*);
}

extern "C" {
bool fn_004505ec(Value* args, int argc) {
    Record* r;
    if (g_004505ec_0->mode) {
        r = &g_004505ec_0->r2[g_004505ec_0->n2];
    } else {
        r = &g_004505ec_0->r1[g_004505ec_0->n1];
    }
    if (r->list && r->count > r->cur) {
        Sub* p = &r->list[r->cur];
        char* size = argc > 0 ? fn_00041bd0(args) : 0;
        p->id = fn_0003f3ec(size, size);
    }
    return 1;
}
}
