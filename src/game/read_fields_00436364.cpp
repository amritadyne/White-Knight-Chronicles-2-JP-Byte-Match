/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

extern "C" int fn_0003f3ec(char*, char*);
struct Sub2 {
    char pad_1[4];
    int id;
    char pad_2[8];
};

struct Sub {
    char pad_3[48];
    Sub2* list;
    u16 count;
    u16 cur;
    char pad_4[24];
};

struct Record {
    char pad_5[12];
    u16 count;
    u16 cur;
    Sub* list;
};

struct Manager {
    char pad_6[12];
    int cur;
    Record* recs;
};

extern Manager* g_00436364_0;

extern "C" {
char* fn_00041bd0(Value*);
}

extern "C" {
int fn_00436364(Value* args, int argc) {
    if (!g_00436364_0->recs[g_00436364_0->cur].list) {
        return 0;
    }
    if (!g_00436364_0->recs[g_00436364_0->cur].count) {
        return 0;
    }
    Sub* r = &g_00436364_0->recs[g_00436364_0->cur].list[g_00436364_0->recs[g_00436364_0->cur].cur];
    if (r->list && r->count > r->cur) {
        Sub2* p = &r->list[r->cur];
        char* size = argc > 0 ? fn_00041bd0(args) : 0;
        p->id = fn_0003f3ec(size, size);
    }
    return 1;
}
}
